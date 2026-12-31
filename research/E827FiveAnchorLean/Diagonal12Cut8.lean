module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.DiagonalCircle12

@[expose] public section

namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def diag12Cut8Base : Sparse := [([0,1],1),([0,0],4)]

def diag12Cut8W2R0 : AxisRow := ⟨[([2,0],27),([1,0],106),([0,0],95)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R0_ok : diag12Cut8W2R0.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R1 : AxisRow := ⟨[([0,1],1),([0,0],-4)],[8],[([0,0],1)],[([0,0],-1)],8,[]⟩
theorem diag12Cut8W2R1_ok : diag12Cut8W2R1.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R2 : AxisRow := ⟨[([4,4],162),([4,3],-4860),([4,2],8586),([4,1],417960),([4,0],-2013498),([3,4],540),([3,3],-19440),([3,2],123390),([3,1],979290),([3,0],-7128405),([2,4],614),([2,3],-34080),([2,2],560862),([2,1],-2347920),([2,0],-321651),([1,4],540),([1,3],-41440),([1,2],979440),([1,1],-7863210),([1,0],19732545),([0,4],452),([0,3],-27120),([0,2],581526),([0,1],-5271480),([0,0],16211097)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R2_ok : diag12Cut8W2R2.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R3 : AxisRow := ⟨[([1,0],1),([0,0],2)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R3_ok : diag12Cut8W2R3.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R4 : AxisRow := ⟨[([0,1],1),([0,0],11)],[7],[([0,0],-1)],[([0,0],1)],7,[]⟩
theorem diag12Cut8W2R4_ok : diag12Cut8W2R4.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R5 : AxisRow := ⟨[([2,1],1),([2,0],9),([1,0],-20),([0,1],1),([0,0],-21)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R5_ok : diag12Cut8W2R5.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R6 : AxisRow := ⟨[([4,4],37),([4,3],185),([4,2],-6264),([4,1],-24660),([4,0],458352),([3,4],58),([3,3],-450),([3,2],-17456),([3,1],1800),([3,0],2511648),([2,4],122),([2,3],-1660),([2,2],-26584),([2,1],285360),([2,0],6722112),([1,4],58),([1,3],-3150),([1,2],-23296),([1,1],574200),([1,0],9931488),([0,4],85),([0,3],-2125),([0,2],-17120),([0,1],315300),([0,0],6042960)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R6_ok : diag12Cut8W2R6.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R7 : AxisRow := ⟨[([1,1],3),([1,0],18),([0,1],4),([0,0],39)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R7_ok : diag12Cut8W2R7.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R8 : AxisRow := ⟨[([3,0],12),([2,0],47),([1,0],103),([0,0],60)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R8_ok : diag12Cut8W2R8.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R9 : AxisRow := ⟨[([2,4],117),([2,3],585),([2,2],-7974),([2,1],-48060),([2,0],556632),([1,4],312),([1,3],1560),([1,2],-21939),([1,1],-87660),([1,0],876852),([0,4],208),([0,3],1040),([0,2],-15201),([0,1],-23940),([0,0],67068)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R9_ok : diag12Cut8W2R9.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R10 : AxisRow := ⟨[([3,2],3),([3,1],-9),([3,0],-162),([2,2],4),([2,1],-57),([2,0],-261),([1,2],3),([1,1],-179),([1,0],843),([0,2],4),([0,1],-117),([0,0],954)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R10_ok : diag12Cut8W2R10.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R11 : AxisRow := ⟨[([3,0],3),([2,0],11),([1,0],19),([0,0],9)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R11_ok : diag12Cut8W2R11.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R12 : AxisRow := ⟨[([2,2],9),([2,1],180),([2,0],1071),([1,2],24),([1,1],480),([1,0],2586),([0,2],16),([0,1],320),([0,0],1494)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R12_ok : diag12Cut8W2R12.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R13 : AxisRow := ⟨[([3,1],3),([3,0],18),([2,1],4),([2,0],-21),([1,1],3),([1,0],-152),([0,1],4),([0,0],-81)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R13_ok : diag12Cut8W2R13.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R14 : AxisRow := ⟨[([6,4],333),([6,3],1665),([6,2],-45126),([6,1],-248940),([6,0],4141368),([5,4],1410),([5,3],390),([5,2],-267315),([5,1],-513540),([5,0],33472980),([4,4],3082),([4,3],-22780),([4,2],-711849),([4,1],2062380),([4,0],128788092),([3,4],4378),([3,3],-75390),([3,2],-1110926),([3,1],11192640),([3,0],289611048),([2,4],4109),([2,3],-121285),([2,2],-1142128),([2,1],20675460),([2,0],401078544),([1,4],2968),([1,3],-101400),([1,2],-785791),([1,1],16896900),([1,0],309758148),([0,4],1360),([0,3],-34000),([0,2],-274145),([0,1],5087100),([0,0],94699260)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R14_ok : diag12Cut8W2R14.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R15 : AxisRow := ⟨[([4,2],405),([4,1],-6075),([4,0],-144342),([3,2],1170),([3,1],-17550),([3,0],-769743),([2,2],485),([2,1],-7275),([2,0],-1770957),([1,2],-520),([1,1],7800),([1,0],-2149173),([0,2],80),([0,1],-1200),([0,0],-1117665)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R15_ok : diag12Cut8W2R15.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R16 : AxisRow := ⟨[([0,1],7),([0,0],102)],[74],[([0,0],-7)],[([0,0],1)],74,[]⟩
theorem diag12Cut8W2R16_ok : diag12Cut8W2R16.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R17 : AxisRow := ⟨[([2,1],9),([2,0],54),([1,1],-15),([1,0],675),([0,1],-46),([0,0],969)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R17_ok : diag12Cut8W2R17.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R18 : AxisRow := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],-1458),([0,2],1),([0,1],-15),([0,0],-1836)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R18_ok : diag12Cut8W2R18.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R19 : AxisRow := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],111),([3,3],-295),([3,2],-37512),([3,1],107820),([3,0],11120976),([2,4],434),([2,3],-4205),([2,2],-122668),([2,1],1023180),([2,0],31281984),([1,4],231),([1,3],-11045),([1,2],-125392),([1,1],1807620),([1,0],41849136),([0,4],380),([0,3],-9055),([0,2],-105640),([0,1],1648680),([0,0],31964760)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R19_ok : diag12Cut8W2R19.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R20 : AxisRow := ⟨[([2,2],9),([2,0],324),([1,2],13),([1,1],-67),([1,0],2478),([0,2],-4),([0,1],-107),([0,0],3066)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R20_ok : diag12Cut8W2R20.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R21 : AxisRow := ⟨[([4,2],9),([4,1],-315),([4,0],1674),([3,2],13),([3,1],-702),([3,0],4563),([2,2],5),([2,1],-812),([2,0],7170),([1,2],13),([1,1],-832),([1,0],8463),([0,2],-4),([0,1],153),([0,0],1206)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R21_ok : diag12Cut8W2R21.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R22 : AxisRow := ⟨[([3,0],27),([2,0],83),([1,0],27),([0,0],-47)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R22_ok : diag12Cut8W2R22.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R23 : AxisRow := ⟨[([4,2],405),([4,1],8100),([4,0],27459),([3,2],1170),([3,1],23400),([3,0],936),([2,2],485),([2,1],9700),([2,0],-322251),([1,2],-520),([1,1],-10400),([1,0],-554034),([0,2],80),([0,1],1600),([0,0],-236610)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R23_ok : diag12Cut8W2R23.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R24 : AxisRow := ⟨[([6,2],405),([6,1],-6075),([6,0],-144342),([5,2],1170),([5,1],-25650),([5,0],-537435),([4,2],890),([4,1],-48900),([4,0],-666873),([3,2],650),([3,1],-54550),([3,0],-273342),([2,2],565),([2,1],-12625),([2,0],199704),([1,2],-520),([1,1],21800),([1,0],258633),([0,2],80),([0,1],-3600),([0,0],-81945)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R24_ok : diag12Cut8W2R24.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R25 : AxisRow := ⟨[([4,2],9),([4,0],-972),([3,2],13),([3,1],-247),([3,0],-3354),([2,2],5),([2,1],-637),([2,0],-4310),([1,2],13),([1,1],-377),([1,0],546),([0,2],-4),([0,1],13),([0,0],4202)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R25_ok : diag12Cut8W2R25.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R26 : AxisRow := ⟨[([2,2],45),([2,1],144),([2,0],-2700),([1,2],85),([1,1],-495),([1,0],-810),([0,2],10),([0,1],-1151),([0,0],6810)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R26_ok : diag12Cut8W2R26.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R27 : AxisRow := ⟨[([2,4],13),([2,3],65),([2,2],-1236),([2,1],15660),([2,0],-253152),([1,4],-26),([1,3],-130),([1,2],822),([1,1],67680),([1,0],-978696),([0,4],13),([0,3],65),([0,2],-1836),([0,1],51660),([0,0],-793152)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R27_ok : diag12Cut8W2R27.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R28 : AxisRow := ⟨[([0,1],7),([0,0],-93)],[121],[([0,0],7)],[([0,0],-1)],121,[]⟩
theorem diag12Cut8W2R28_ok : diag12Cut8W2R28.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R29 : AxisRow := ⟨[([2,4],56),([2,3],480),([2,2],-8172),([2,1],-9180),([2,0],561816),([1,4],-39),([1,3],-145),([1,2],-1392),([1,1],124020),([1,0],-1130544),([0,4],4),([0,3],295),([0,2],-10728),([0,1],175680),([0,0],-1125576)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R29_ok : diag12Cut8W2R29.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R30 : AxisRow := ⟨[([2,2],16),([2,1],-240),([2,0],1224),([1,2],17),([1,1],-190),([1,0],2568),([0,2],9),([0,1],-590),([0,0],5856)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R30_ok : diag12Cut8W2R30.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R31 : AxisRow := ⟨[([6,4],162),([6,3],-4860),([6,2],-88614),([6,1],1875960),([6,0],-7480998),([5,4],216),([5,3],-9720),([5,2],-557982),([5,1],11078370),([5,0],-47752659),([4,4],-304),([4,3],-60),([4,2],-1351332),([4,1],27701460),([4,0],-133270839),([3,4],-148),([3,3],7280),([3,2],-1824294),([3,1],40903920),([3,0],-224183808),([2,4],-14),([2,3],21680),([2,2],-1436892),([2,1],34612020),([2,0],-225738144),([1,4],-364),([1,3],12800),([1,2],-79812),([1,1],7521750),([1,0],-95849649),([0,4],452),([0,3],-27120),([0,2],577926),([0,1],-5703480),([0,0],3251097)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R31_ok : diag12Cut8W2R31.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R32 : AxisRow := ⟨[([4,4],1296),([4,3],17820),([4,2],-251667),([4,1],-1419120),([4,0],13048371),([3,4],4320),([3,3],49680),([3,2],-1230930),([3,1],-3076380),([3,0],56356560),([2,4],2912),([2,3],37560),([2,2],-2321739),([2,1],6631740),([2,0],65797677),([1,4],-1680),([1,3],41180),([1,2],-2234280),([1,1],20346120),([1,0],-2043090),([0,4],-884),([0,3],57040),([0,2],-1041072),([0,1],12220560),([0,0],-25294194)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R32_ok : diag12Cut8W2R32.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R33 : AxisRow := ⟨[([3,1],9),([3,0],54),([2,1],72),([2,0],-423),([1,1],79),([1,0],-876),([0,1],-18),([0,0],-63)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R33_ok : diag12Cut8W2R33.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R34 : AxisRow := ⟨[([4,2],63),([4,1],720),([4,0],-7668),([3,2],191),([3,1],1215),([3,0],-22086),([2,2],305),([2,1],125),([2,0],-33090),([1,2],291),([1,1],-1535),([1,0],-29586),([0,2],2),([0,1],-2445),([0,0],2718)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R34_ok : diag12Cut8W2R34.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R35 : AxisRow := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-29)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R35_ok : diag12Cut8W2R35.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R36 : AxisRow := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],-14),([1,1],1),([1,0],-46),([0,1],-1),([0,0],36)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R36_ok : diag12Cut8W2R36.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R37 : AxisRow := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,1],-40),([2,0],-164),([1,2],1),([1,1],-20),([1,0],204),([0,2],-1),([0,1],10),([0,0],416)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R37_ok : diag12Cut8W2R37.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R38 : AxisRow := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-101)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R38_ok : diag12Cut8W2R38.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R39 : AxisRow := ⟨[([2,1],17),([2,0],-87),([1,1],16),([1,0],-146),([0,1],15),([0,0],-475)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R39_ok : diag12Cut8W2R39.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2R40 : AxisRow := ⟨[([3,1],13),([3,0],162),([2,1],13),([2,0],82),([1,1],27),([1,0],158),([0,1],-5),([0,0],-210)],[4,1],[([0,0],1)],[],1,[[4,1]]⟩
theorem diag12Cut8W2R40_ok : diag12Cut8W2R40.valid true diag12Cut8Base = true := by decide +kernel
def diag12Cut8W2Pool : List Coeffs := [[4,1]]
def diag12Cut8W2Rows : List AxisRow := [diag12Cut8W2R0,diag12Cut8W2R1,diag12Cut8W2R2,diag12Cut8W2R3,diag12Cut8W2R4,diag12Cut8W2R5,diag12Cut8W2R6,diag12Cut8W2R7,diag12Cut8W2R8,diag12Cut8W2R9,diag12Cut8W2R10,diag12Cut8W2R11,diag12Cut8W2R12,diag12Cut8W2R13,diag12Cut8W2R14,diag12Cut8W2R15,diag12Cut8W2R16,diag12Cut8W2R17,diag12Cut8W2R18,diag12Cut8W2R19,diag12Cut8W2R20,diag12Cut8W2R21,diag12Cut8W2R22,diag12Cut8W2R23,diag12Cut8W2R24,diag12Cut8W2R25,diag12Cut8W2R26,diag12Cut8W2R27,diag12Cut8W2R28,diag12Cut8W2R29,diag12Cut8W2R30,diag12Cut8W2R31,diag12Cut8W2R32,diag12Cut8W2R33,diag12Cut8W2R34,diag12Cut8W2R35,diag12Cut8W2R36,diag12Cut8W2R37,diag12Cut8W2R38,diag12Cut8W2R39,diag12Cut8W2R40]
theorem diag12Cut8W2_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag12Cut8Base = 0)
    (windows : diagonal12Family.hits s t) : HasRoot t diag12Cut8W2Pool := by
  apply axis_window_sound (second := true) (base := diag12Cut8Base) (pool := diag12Cut8W2Pool) (rows := diag12Cut8W2Rows) (g := diagonal12Window2.candidates diagonal12Guards) (s := s) (t := t)
  · decide
  · simp only [diag12Cut8W2Rows,List.all_cons,List.all_nil,Bool.true_and,diag12Cut8W2R0_ok,diag12Cut8W2R1_ok,diag12Cut8W2R2_ok,diag12Cut8W2R3_ok,diag12Cut8W2R4_ok,diag12Cut8W2R5_ok,diag12Cut8W2R6_ok,diag12Cut8W2R7_ok,diag12Cut8W2R8_ok,diag12Cut8W2R9_ok,diag12Cut8W2R10_ok,diag12Cut8W2R11_ok,diag12Cut8W2R12_ok,diag12Cut8W2R13_ok,diag12Cut8W2R14_ok,diag12Cut8W2R15_ok,diag12Cut8W2R16_ok,diag12Cut8W2R17_ok,diag12Cut8W2R18_ok,diag12Cut8W2R19_ok,diag12Cut8W2R20_ok,diag12Cut8W2R21_ok,diag12Cut8W2R22_ok,diag12Cut8W2R23_ok,diag12Cut8W2R24_ok,diag12Cut8W2R25_ok,diag12Cut8W2R26_ok,diag12Cut8W2R27_ok,diag12Cut8W2R28_ok,diag12Cut8W2R29_ok,diag12Cut8W2R30_ok,diag12Cut8W2R31_ok,diag12Cut8W2R32_ok,diag12Cut8W2R33_ok,diag12Cut8W2R34_ok,diag12Cut8W2R35_ok,diag12Cut8W2R36_ok,diag12Cut8W2R37_ok,diag12Cut8W2R38_ok,diag12Cut8W2R39_ok,diag12Cut8W2R40_ok]
  · decide
  · exact hb
  · exact windows diagonal12Window2 (by simp [diagonal12Family,diagonal12Windows])

theorem diag12Cut8_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag12Cut8Base = 0)
    (windows : diagonal12Family.hits s t) : HasRoot t [[4,1]] := by
  have h0 := diag12Cut8W2_root hb windows
  exact h0

end E827.FiveAnchor
