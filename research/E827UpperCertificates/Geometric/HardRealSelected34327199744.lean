import HardUsed34327199744
import E827UpperPackedWindows

/-! Actual geometric interpretations for the constraints occurring in this chamber's certificate. -/
namespace E827Hard.M34327199744
set_option maxRecDepth 50000
set_option maxHeartbeats 5000000
private theorem four0123 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 < 0 :=
  signLow matched 0 1 2 3 (by decide) (by decide) (by decide) (by decide)
private theorem four0126 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 2 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0134 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 1 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0136 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 3 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 3 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0145 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 0 1 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0146 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 4 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0156 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 1 + L (realVars x) 5 + L (realVars x) 6 < 0 :=
  signLow matched 0 1 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0234 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 0 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four0235 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 0 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0245 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 0 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four0246 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 0 2 4 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0256 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    0 < L (realVars x) 0 + L (realVars x) 2 + L (realVars x) 5 + L (realVars x) 6 :=
  signHigh matched 0 2 5 6 (by decide) (by decide) (by decide) (by decide)
private theorem four0345 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    0 < L (realVars x) 0 + L (realVars x) 3 + L (realVars x) 4 + L (realVars x) 5 :=
  signHigh matched 0 3 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1234 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 4 < 0 :=
  signLow matched 1 2 3 4 (by decide) (by decide) (by decide) (by decide)
private theorem four1235 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 3 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 3 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1245 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 5 < 0 :=
  signLow matched 1 2 4 5 (by decide) (by decide) (by decide) (by decide)
private theorem four1246 {x : Fin 7 → ℝ} (matched : Matches x 34327199744) :
    L (realVars x) 1 + L (realVars x) 2 + L (realVars x) 4 + L (realVars x) 6 < 0 :=
  signLow matched 1 2 4 6 (by decide) (by decide) (by decide) (by decide)
theorem real_selected_inputs (x : Fin 7 → ℝ) (hp : ∀ i, 0 < x i) (ord : StrictMono x)
    (matched : Matches x 34327199744) (ng : ¬Good x) :
    ∀ i : Fin 125, Input (realVars x) (used i)
  | ⟨0, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 0 0 (by decide)
    linarith only [four0123 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide), geoInc x hp ord (show (1 : Fin 7) < 2 by decide), geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨1, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 0 (by decide)
    linarith only [four0145 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨2, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 0 0 (by decide)
    linarith only [four0146 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨3, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 0 1 (by decide)
    linarith only [four0134 matched]
  | ⟨4, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 1 (by decide)
    linarith only [four0145 matched]
  | ⟨5, _⟩ => by
    apply geoSwap_negative x hp ord 5 6 0 1 (by decide)
    linarith only [four0156 matched]
  | ⟨6, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 0 2 (by decide)
    linarith only [four0234 matched]
  | ⟨7, _⟩ => by
    apply geoSwap_negative x hp ord 3 5 0 2 (by decide)
    linarith only [four0235 matched]
  | ⟨8, _⟩ => by
    apply geoSwap_negative x hp ord 4 5 0 2 (by decide)
    linarith only [four0245 matched]
  | ⟨9, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 0 2 (by decide)
    linarith only [four0246 matched]
  | ⟨10, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 2 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨11, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 0 3 (by decide)
    linarith only [four0123 matched]
  | ⟨12, _⟩ => by
    apply geoSwap_negative x hp ord 1 6 0 3 (by decide)
    linarith only [four0136 matched]
  | ⟨13, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 3 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨14, _⟩ => by
    apply (geoSwap x hp ord 4 6 0 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨15, _⟩ => by
    apply (geoSwap x hp ord 5 6 0 3 (by decide)).1.mpr
    linarith only [four0256 matched, geoInc x hp ord (show (2 : Fin 7) < 3 by decide)]
  | ⟨16, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 4 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (3 : Fin 7) < 4 by decide)]
  | ⟨17, _⟩ => by
    apply geoSwap_negative x hp ord 1 5 0 5 (by decide)
    linarith only [four0156 matched, geoInc x hp ord (show (5 : Fin 7) < 6 by decide)]
  | ⟨18, _⟩ => by
    apply geoSwap_negative x hp ord 1 6 0 5 (by decide)
    linarith only [four0156 matched]
  | ⟨19, _⟩ => by
    apply (geoSwap x hp ord 2 6 0 5 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨20, _⟩ => by
    apply (geoSwap x hp ord 3 4 0 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨21, _⟩ => by
    apply (geoSwap x hp ord 3 5 0 5 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (4 : Fin 7) < 5 by decide)]
  | ⟨22, _⟩ => by
    apply (geoSwap x hp ord 4 5 0 5 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (3 : Fin 7) < 4 by decide), geoInc x hp ord (show (4 : Fin 7) < 5 by decide)]
  | ⟨23, _⟩ => by
    apply geoSwap_negative x hp ord 1 5 0 6 (by decide)
    linarith only [four0156 matched]
  | ⟨24, _⟩ => by
    apply (geoSwap x hp ord 2 5 0 6 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨25, _⟩ => by
    apply geoSwap_negative x hp ord 3 4 1 2 (by decide)
    linarith only [four1234 matched]
  | ⟨26, _⟩ => by
    apply geoSwap_negative x hp ord 4 6 1 2 (by decide)
    linarith only [four1246 matched]
  | ⟨27, _⟩ => by
    apply (geoSwap x hp ord 4 5 1 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (0 : Fin 7) < 1 by decide)]
  | ⟨28, _⟩ => by
    apply geoSwap_negative x hp ord 0 6 1 5 (by decide)
    linarith only [four0156 matched]
  | ⟨29, _⟩ => by
    apply geoSwap_negative x hp ord 2 4 1 5 (by decide)
    linarith only [four1245 matched]
  | ⟨30, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 1 6 (by decide)
    linarith only [four0126 matched, geoInc x hp ord (show (1 : Fin 7) < 2 by decide)]
  | ⟨31, _⟩ => by
    apply geoSwap_negative x hp ord 2 4 1 6 (by decide)
    linarith only [four1246 matched]
  | ⟨32, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 2 3 (by decide)
    linarith only [four0123 matched]
  | ⟨33, _⟩ => by
    apply (geoSwap x hp ord 4 5 2 3 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (0 : Fin 7) < 2 by decide)]
  | ⟨34, _⟩ => by
    apply (geoSwap x hp ord 3 4 2 5 (by decide)).1.mpr
    linarith only [four0345 matched, geoInc x hp ord (show (0 : Fin 7) < 2 by decide)]
  | ⟨35, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 2 6 (by decide)
    linarith only [four0126 matched]
  | ⟨36, _⟩ => by
    apply geoSwap_negative x hp ord 0 2 3 5 (by decide)
    linarith only [four0235 matched]
  | ⟨37, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 3 5 (by decide)
    linarith only [four1235 matched]
  | ⟨38, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 3 6 (by decide)
    linarith only [four0136 matched]
  | ⟨39, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 4 4 (by decide)
    linarith only [four0145 matched, geoInc x hp ord (show (4 : Fin 7) < 5 by decide)]
  | ⟨40, _⟩ => by
    apply (geoSwap x hp ord 0 3 4 5 (by decide)).1.mpr
    linarith only [four0345 matched]
  | ⟨41, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 4 5 (by decide)
    linarith only [four1245 matched]
  | ⟨42, _⟩ => by
    apply geoSwap_negative x hp ord 1 2 4 6 (by decide)
    linarith only [four1246 matched]
  | ⟨43, _⟩ => by
    apply geoSwap_negative x hp ord 0 1 5 6 (by decide)
    linarith only [four0156 matched]
  | ⟨44, _⟩ => by
    apply (geoSwap x hp ord 0 2 5 6 (by decide)).1.mpr
    linarith only [four0256 matched]
  | ⟨45, _⟩ => by
    exact geoMonge x hp ord 0 1 0 1 (by decide) (by decide)
  | ⟨46, _⟩ => by
    exact geoMonge x hp ord 0 1 1 2 (by decide) (by decide)
  | ⟨47, _⟩ => by
    exact geoMonge x hp ord 0 1 2 3 (by decide) (by decide)
  | ⟨48, _⟩ => by
    exact geoMonge x hp ord 0 1 3 4 (by decide) (by decide)
  | ⟨49, _⟩ => by
    exact geoMonge x hp ord 0 1 4 5 (by decide) (by decide)
  | ⟨50, _⟩ => by
    exact geoMonge x hp ord 0 1 5 6 (by decide) (by decide)
  | ⟨51, _⟩ => by
    exact geoMonge x hp ord 1 2 1 2 (by decide) (by decide)
  | ⟨52, _⟩ => by
    exact geoMonge x hp ord 1 2 2 3 (by decide) (by decide)
  | ⟨53, _⟩ => by
    exact geoMonge x hp ord 1 2 3 4 (by decide) (by decide)
  | ⟨54, _⟩ => by
    exact geoMonge x hp ord 2 3 5 6 (by decide) (by decide)
  | ⟨55, _⟩ => by
    exact geoMonge x hp ord 3 4 4 5 (by decide) (by decide)
  | ⟨56, _⟩ => by
    exact geoMonge x hp ord 3 4 5 6 (by decide) (by decide)
  | ⟨57, _⟩ => by
    exact geoMonge x hp ord 3 5 4 5 (by decide) (by decide)
  | ⟨58, _⟩ => by
    exact geoMonge x hp ord 4 5 4 5 (by decide) (by decide)
  | ⟨59, _⟩ => by
    exact geoMonge x hp ord 4 5 5 6 (by decide) (by decide)
  | ⟨60, _⟩ => by
    exact geoMonge x hp ord 5 6 5 6 (by decide) (by decide)
  | ⟨61, _⟩ => by
    exact geoInc x hp ord (show (0 : Fin 7) < 1 by decide)
  | ⟨62, _⟩ => by
    exact geoInc x hp ord (show (3 : Fin 7) < 4 by decide)
  | ⟨63, _⟩ => by
    exact geoInc x hp ord (show (5 : Fin 7) < 6 by decide)
  | ⟨64, _⟩ => by
    exact four0156 matched
  | ⟨65, _⟩ => by
    exact four0256 matched
  | ⟨66, _⟩ => by
    exact four0345 matched
  | ⟨67, _⟩ => by
    exact four1246 matched
  | ⟨68, _⟩ => by
    exact (geoSwap x hp ord 0 1 6 6 (by decide)).1
  | ⟨69, _⟩ => by
    exact (geoSwap x hp ord 0 1 6 6 (by decide)).2
  | ⟨70, _⟩ => by
    exact (geoSwap x hp ord 0 2 5 5 (by decide)).1
  | ⟨71, _⟩ => by
    exact (geoSwap x hp ord 0 3 3 5 (by decide)).1
  | ⟨72, _⟩ => by
    exact (geoSwap x hp ord 0 3 3 5 (by decide)).2
  | ⟨73, _⟩ => by
    exact (geoSwap x hp ord 0 3 4 4 (by decide)).1
  | ⟨74, _⟩ => by
    exact (geoSwap x hp ord 0 5 2 5 (by decide)).1
  | ⟨75, _⟩ => by
    exact (geoSwap x hp ord 1 2 5 5 (by decide)).1
  | ⟨76, _⟩ => by
    exact (geoSwap x hp ord 1 3 3 4 (by decide)).1
  | ⟨77, _⟩ => by
    exact (geoSwap x hp ord 1 3 3 4 (by decide)).2
  | ⟨78, _⟩ => by
    exact (geoSwap x hp ord 1 3 4 4 (by decide)).1
  | ⟨79, _⟩ => by
    exact (geoSwap x hp ord 1 3 4 4 (by decide)).2
  | ⟨80, _⟩ => by
    exact (geoSwap x hp ord 1 5 1 6 (by decide)).1
  | ⟨81, _⟩ => by
    exact (geoSwap x hp ord 1 5 1 6 (by decide)).2
  | ⟨82, _⟩ => by
    exact (geoSwap x hp ord 1 5 3 3 (by decide)).1
  | ⟨83, _⟩ => by
    exact (geoSwap x hp ord 1 6 0 6 (by decide)).1
  | ⟨84, _⟩ => by
    exact (geoSwap x hp ord 1 6 0 6 (by decide)).2
  | ⟨85, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 4 (by decide)).1
  | ⟨86, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 5 (by decide)).1
  | ⟨87, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 6 (by decide)).1
  | ⟨88, _⟩ => by
    exact (geoSwap x hp ord 2 3 2 6 (by decide)).2
  | ⟨89, _⟩ => by
    exact (geoSwap x hp ord 2 4 2 3 (by decide)).1
  | ⟨90, _⟩ => by
    exact (geoSwap x hp ord 2 5 0 5 (by decide)).1
  | ⟨91, _⟩ => by
    exact (geoSwap x hp ord 2 5 1 5 (by decide)).1
  | ⟨92, _⟩ => by
    exact (geoSwap x hp ord 2 6 2 3 (by decide)).1
  | ⟨93, _⟩ => by
    exact (geoSwap x hp ord 2 6 2 3 (by decide)).2
  | ⟨94, _⟩ => by
    exact (geoSwap x hp ord 3 4 0 4 (by decide)).1
  | ⟨95, _⟩ => by
    exact (geoSwap x hp ord 3 4 1 3 (by decide)).1
  | ⟨96, _⟩ => by
    exact (geoSwap x hp ord 3 4 1 3 (by decide)).2
  | ⟨97, _⟩ => by
    exact (geoSwap x hp ord 3 4 1 4 (by decide)).1
  | ⟨98, _⟩ => by
    exact (geoSwap x hp ord 3 4 1 4 (by decide)).2
  | ⟨99, _⟩ => by
    exact (geoSwap x hp ord 3 4 2 2 (by decide)).1
  | ⟨100, _⟩ => by
    exact (geoSwap x hp ord 3 5 0 3 (by decide)).1
  | ⟨101, _⟩ => by
    exact (geoSwap x hp ord 3 5 0 3 (by decide)).2
  | ⟨102, _⟩ => by
    exact (geoSwap x hp ord 3 5 1 3 (by decide)).1
  | ⟨103, _⟩ => by
    exact (geoSwap x hp ord 3 5 2 2 (by decide)).1
  | ⟨104, _⟩ => by
    exact (geoSwap x hp ord 5 6 1 1 (by decide)).1
  | ⟨105, _⟩ => by
    exact (geoSwap x hp ord 5 6 1 1 (by decide)).2
  | ⟨106, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 4] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨107, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨108, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 3, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨109, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨110, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 2, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨111, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨112, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨113, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 3, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨114, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 1, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨115, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 5] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨116, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨117, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 3, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨118, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 2, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨119, _⟩ => by
    exact packed_window x hp ord matched ng ![0, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨120, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 2, 3, 4, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨121, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 2, 3, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨122, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 2, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨123, _⟩ => by
    exact packed_window x hp ord matched ng ![1, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨124, _⟩ => by
    exact packed_window x hp ord matched ng ![2, 3, 4, 5, 6] (Fin.strictMono_iff_lt_succ.mpr (by decide))
  | ⟨_ + 125, h⟩ => by omega
end E827Hard.M34327199744
