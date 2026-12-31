module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.DiagonalCircle11

@[expose] public section

namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def diag11Cut26Base : Sparse := [([0,1],17),([0,0],-87)]

def diag11Cut26W1R0 : AxisRow := ⟨[([2,0],27),([1,0],32),([0,0],-47)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R0_ok : diag11Cut26W1R0.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R1 : AxisRow := ⟨[([0,1],1),([0,0],-11)],[100],[([0,0],1)],[([0,0],-17)],100,[]⟩
theorem diag11Cut26W1R1_ok : diag11Cut26W1R1.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R2 : AxisRow := ⟨[([4,4],81),([4,3],-2430),([4,2],4293),([4,1],208980),([4,0],-1006749),([3,4],-324),([3,3],9882),([3,2],-33939),([3,1],-634797),([3,0],3127653),([2,4],505),([2,3],-12882),([2,2],55602),([2,1],112347),([2,0],1677753),([1,4],-324),([1,3],-1096),([1,2],60984),([1,1],516366),([1,0],-9767655),([0,4],424),([0,3],2544),([0,2],-74052),([0,1],-251424),([0,0],4545558)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R2_ok : diag11Cut26W1R2.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R3 : AxisRow := ⟨[([1,0],2),([0,0],1)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R3_ok : diag11Cut26W1R3.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R4 : AxisRow := ⟨[([0,1],1),([0,0],4)],[155],[([0,0],-1)],[([0,0],17)],155,[]⟩
theorem diag11Cut26W1R4_ok : diag11Cut26W1R4.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R5 : AxisRow := ⟨[([2,1],1),([2,0],-24),([1,0],2),([0,1],1),([0,0],12)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R5_ok : diag11Cut26W1R5.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R6 : AxisRow := ⟨[([4,4],37),([4,3],-1295),([4,2],12036),([4,1],-79380),([4,0],317952),([3,4],262),([3,3],-9096),([3,2],51682),([3,1],231336),([3,0],-1140984),([2,4],890),([2,3],-29294),([2,2],177944),([2,1],1074504),([2,0],-12570144),([1,4],262),([1,3],1968),([1,2],-273862),([1,1],771912),([1,0],12356520),([0,4],853),([0,3],853),([0,2],-102584),([0,1],89052),([0,0],7096176)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R6_ok : diag11Cut26W1R6.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R7 : AxisRow := ⟨[([1,1],3),([1,0],18),([0,1],4),([0,0],-126)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R7_ok : diag11Cut26W1R7.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R8 : AxisRow := ⟨[([3,0],48),([2,0],137),([1,0],451),([0,0],-84)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R8_ok : diag11Cut26W1R8.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R9 : AxisRow := ⟨[([2,4],117),([2,3],-4095),([2,2],37926),([2,1],-41580),([2,0],-318168),([1,4],312),([1,3],-10920),([1,2],269886),([1,1],-2945880),([1,0],11058552),([0,4],208),([0,3],-7280),([0,2],-20076),([0,1],1396080),([0,0],-6739632)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R9_ok : diag11Cut26W1R9.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R10 : AxisRow := ⟨[([3,2],3),([3,1],-9),([3,0],-162),([2,2],4),([2,1],-156),([2,0],1125),([1,2],3),([1,1],107),([1,0],-411),([0,2],4),([0,1],-18),([0,0],-432)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R10_ok : diag11Cut26W1R10.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R11 : AxisRow := ⟨[([3,0],21),([2,0],14),([1,0],217),([0,0],-33)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R11_ok : diag11Cut26W1R11.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R12 : AxisRow := ⟨[([2,2],9),([2,1],-180),([2,0],-144),([1,2],24),([1,1],-480),([1,0],10416),([0,2],16),([0,1],-320),([0,0],-5856)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R12_ok : diag11Cut26W1R12.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R13 : AxisRow := ⟨[([3,1],3),([3,0],18),([2,1],4),([2,0],-120),([1,1],3),([1,0],134),([0,1],4),([0,0],18)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R13_ok : diag11Cut26W1R13.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R14 : AxisRow := ⟨[([6,4],333),([6,3],-11655),([6,2],130374),([6,1],-903420),([6,0],3266568),([5,4],3246),([5,3],-112944),([5,2],1370352),([5,1],-6301296),([5,0],13804992),([4,4],14890),([4,3],-502670),([4,2],7523640),([4,1],-49901880),([4,0],71975520),([3,4],27910),([3,3],-830880),([3,2],12293710),([3,1],-105618120),([3,0],457637880),([2,4],28205),([2,3],-413795),([2,2],-5463790),([2,1],226724820),([2,0],-1600942440),([1,4],24664),([1,3],51960),([1,2],-7617058),([1,1],-8166360),([1,0],1498833144),([0,4],13648),([0,3],13648),([0,2],-1708844),([0,1],-6081168),([0,0],-95127984)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R14_ok : diag11Cut26W1R14.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R15 : AxisRow := ⟨[([4,2],405),([4,1],-6075),([4,0],-144342),([3,2],-1170),([3,1],17550),([3,0],-629694),([2,2],9845),([2,1],-147675),([2,0],759402),([1,2],-13000),([1,1],195000),([1,0],8674614),([0,2],50000),([0,1],-750000),([0,0],-17332812)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R15_ok : diag11Cut26W1R15.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R16 : AxisRow := ⟨[([0,1],1),([0,0],54)],[1005],[([0,0],-1)],[([0,0],17)],1005,[]⟩
theorem diag11Cut26W1R16_ok : diag11Cut26W1R16.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R17 : AxisRow := ⟨[([2,1],9),([2,0],54),([1,1],-15),([1,0],-612),([0,1],64),([0,0],738)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R17_ok : diag11Cut26W1R17.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R18 : AxisRow := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-14),([1,1],210),([1,0],-6966),([0,2],49),([0,1],-735),([0,0],-15444)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R18_ok : diag11Cut26W1R18.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R19 : AxisRow := ⟨[([4,4],44),([4,3],-2940),([4,2],62622),([4,1],-550260),([4,0],1916784),([3,4],-81),([3,3],-4592),([3,2],191529),([3,1],-1952028),([3,0],6011172),([2,4],590),([2,3],-27658),([2,2],490148),([2,1],-2787672),([2,0],-1671408),([1,4],279),([1,3],-19084),([1,2],61781),([1,1],5252244),([1,0],-47678220),([0,4],3776),([0,3],-2174),([0,2],-537088),([0,1],4800084),([0,0],73666152)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R19_ok : diag11Cut26W1R19.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R20 : AxisRow := ⟨[([2,2],9),([2,0],-972),([1,2],-13),([1,1],710),([1,0],-4560),([0,2],100),([0,1],-3470),([0,0],18348)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R20_ok : diag11Cut26W1R20.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R21 : AxisRow := ⟨[([4,2],9),([4,1],45),([4,0],-1026),([3,2],-13),([3,1],663),([3,0],-3159),([2,2],109),([2,1],-2627),([2,0],12300),([1,2],-13),([1,1],377),([1,0],13845),([0,2],100),([0,1],630),([0,0],-10152)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R21_ok : diag11Cut26W1R21.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R22 : AxisRow := ⟨[([3,0],27),([2,0],-122),([1,0],339),([0,0],-31)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R22_ok : diag11Cut26W1R22.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R23 : AxisRow := ⟨[([4,2],405),([4,1],-8100),([4,0],-89424),([3,2],-1170),([3,1],23400),([3,0],-672048),([2,2],9845),([2,1],-196900),([2,0],1620144),([1,2],-13000),([1,1],260000),([1,0],6462768),([0,2],50000),([0,1],-1000000),([0,0],-10606944)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R23_ok : diag11Cut26W1R23.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R24 : AxisRow := ⟨[([6,2],405),([6,1],-6075),([6,0],-144342),([5,2],-1170),([5,1],18360),([5,0],-584496),([4,2],10250),([4,1],-141510),([4,0],1364040),([3,2],-14170),([3,1],190120),([3,0],6703470),([2,2],59845),([2,1],-569255),([2,0],-20093970),([1,2],-13000),([1,1],-173000),([1,0],4503054),([0,2],50000),([0,1],1050000),([0,0],4674132)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R24_ok : diag11Cut26W1R24.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R25 : AxisRow := ⟨[([4,2],9),([4,0],324),([3,2],-13),([3,1],728),([3,0],-9204),([2,2],109),([2,1],-3172),([2,0],33980),([1,2],-13),([1,1],442),([1,0],-32760),([0,2],100),([0,1],130),([0,0],-1652)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R25_ok : diag11Cut26W1R25.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R26 : AxisRow := ⟨[([2,2],9),([2,1],-720),([2,0],5076),([1,2],-23),([1,1],2334),([1,0],-17496),([0,2],-80),([0,1],-958),([0,0],9948)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R26_ok : diag11Cut26W1R26.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R27 : AxisRow := ⟨[([2,4],13),([2,3],-455),([2,2],-4536),([2,1],142380),([2,0],-652752),([1,4],-182),([1,3],6370),([1,2],-180246),([1,1],2101680),([1,0],-8060472),([0,4],637),([0,3],-22295),([0,2],77736),([0,1],1936620),([0,0],-10816848)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R27_ok : diag11Cut26W1R27.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R28 : AxisRow := ⟨[([0,1],7),([0,0],-12)],[405],[([0,0],-7)],[([0,0],17)],405,[]⟩
theorem diag11Cut26W1R28_ok : diag11Cut26W1R28.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R29 : AxisRow := ⟨[([2,4],4),([2,3],60),([2,2],-6678),([2,1],86940),([2,0],-396576),([1,4],39),([1,3],-1240),([1,2],7917),([1,1],39060),([1,0],-291276),([0,4],56),([0,3],490),([0,2],-12372),([0,1],-28980),([0,0],538056)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R29_ok : diag11Cut26W1R29.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R30 : AxisRow := ⟨[([2,2],16),([2,1],-240),([2,0],1224),([1,2],23),([1,1],-59),([1,0],-1614),([0,2],105),([0,1],323),([0,0],-6378)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R30_ok : diag11Cut26W1R30.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R31 : AxisRow := ⟨[([6,4],81),([6,3],-2430),([6,2],-44307),([6,1],937980),([6,0],-3740499),([5,4],-1458),([5,3],43902),([5,2],-798741),([5,1],6961383),([5,0],-22052736),([4,4],9010),([4,3],-270300),([4,2],3597705),([4,1],-25286175),([4,0],81806760),([3,4],-23270),([3,3],663470),([3,2],-6009255),([3,1],9143055),([3,0],13672125),([2,4],29705),([2,3],-613330),([2,2],3011070),([2,1],3206655),([2,0],104188275),([1,4],-21812),([1,3],-89320),([1,2],4858944),([1,1],13590270),([1,0],-551692107),([0,4],20776),([0,3],124656),([0,2],-4168548),([0,1],-12967776),([0,0],222537942)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R31_ok : diag11Cut26W1R31.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R32 : AxisRow := ⟨[([4,4],324),([4,3],-17820),([4,2],352917),([4,1],-2833380),([4,0],7359984),([3,4],-1296),([3,3],70308),([3,2],-1187946),([3,1],8203032),([3,0],-13884048),([2,4],2000),([2,3],-120768),([2,2],1021293),([2,1],2769228),([2,0],-62652528),([1,4],-2016),([1,3],213016),([1,2],-1280664),([1,1],-13873536),([1,0],153068400),([0,4],-4784),([0,3],-78304),([0,2],945552),([0,1],3777984),([0,0],-72798048)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R32_ok : diag11Cut26W1R32.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R33 : AxisRow := ⟨[([3,1],9),([3,0],54),([2,1],6),([2,0],-324),([1,1],-97),([1,0],1038),([0,1],48),([0,0],-162)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R33_ok : diag11Cut26W1R33.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R34 : AxisRow := ⟨[([4,2],45),([4,1],-1008),([4,0],5940),([3,2],-79),([3,1],672),([3,0],-5724),([2,2],221),([2,1],-2324),([2,0],17916),([1,2],-1371),([1,1],22778),([1,0],-146976),([0,2],320),([0,1],-8358),([0,0],47340)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R34_ok : diag11Cut26W1R34.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R35 : AxisRow := ⟨[([1,1],1),([1,0],16),([0,1],-7),([0,0],188)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R35_ok : diag11Cut26W1R35.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R36 : AxisRow := ⟨[([3,1],1),([3,0],21),([2,1],-7),([2,0],155),([1,1],1),([1,0],43),([0,1],-7),([0,0],-99)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R36_ok : diag11Cut26W1R36.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R37 : AxisRow := ⟨[([3,2],1),([3,1],7),([3,0],6),([2,2],-7),([2,1],253),([2,0],-2150),([1,2],1),([1,1],29),([1,0],1818),([0,2],-7),([0,1],-1),([0,0],566)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R37_ok : diag11Cut26W1R37.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R38 : AxisRow := ⟨[([1,1],1),([1,0],-24),([0,1],1),([0,0],20)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R38_ok : diag11Cut26W1R38.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R39 : AxisRow := ⟨[([2,1],17),([2,0],-168),([1,1],40),([1,0],-436),([0,1],87),([0,0],1084)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R39_ok : diag11Cut26W1R39.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1R40 : AxisRow := ⟨[([3,1],11),([3,0],-174),([2,1],29),([2,0],-626),([1,1],117),([1,0],-898),([0,1],-13),([0,0],642)],[-87,17],[([0,0],1)],[],1,[[-87,17]]⟩
theorem diag11Cut26W1R40_ok : diag11Cut26W1R40.valid true diag11Cut26Base = true := by decide +kernel
def diag11Cut26W1Pool : List Coeffs := [[-87,17]]
def diag11Cut26W1Rows : List AxisRow := [diag11Cut26W1R0,diag11Cut26W1R1,diag11Cut26W1R2,diag11Cut26W1R3,diag11Cut26W1R4,diag11Cut26W1R5,diag11Cut26W1R6,diag11Cut26W1R7,diag11Cut26W1R8,diag11Cut26W1R9,diag11Cut26W1R10,diag11Cut26W1R11,diag11Cut26W1R12,diag11Cut26W1R13,diag11Cut26W1R14,diag11Cut26W1R15,diag11Cut26W1R16,diag11Cut26W1R17,diag11Cut26W1R18,diag11Cut26W1R19,diag11Cut26W1R20,diag11Cut26W1R21,diag11Cut26W1R22,diag11Cut26W1R23,diag11Cut26W1R24,diag11Cut26W1R25,diag11Cut26W1R26,diag11Cut26W1R27,diag11Cut26W1R28,diag11Cut26W1R29,diag11Cut26W1R30,diag11Cut26W1R31,diag11Cut26W1R32,diag11Cut26W1R33,diag11Cut26W1R34,diag11Cut26W1R35,diag11Cut26W1R36,diag11Cut26W1R37,diag11Cut26W1R38,diag11Cut26W1R39,diag11Cut26W1R40]
theorem diag11Cut26W1_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag11Cut26Base = 0)
    (windows : diagonal11Family.hits s t) : HasRoot t diag11Cut26W1Pool := by
  apply axis_window_sound (second := true) (base := diag11Cut26Base) (pool := diag11Cut26W1Pool) (rows := diag11Cut26W1Rows) (g := diagonal11Window1.candidates diagonal11Guards) (s := s) (t := t)
  · decide
  · simp only [diag11Cut26W1Rows,List.all_cons,List.all_nil,Bool.true_and,diag11Cut26W1R0_ok,diag11Cut26W1R1_ok,diag11Cut26W1R2_ok,diag11Cut26W1R3_ok,diag11Cut26W1R4_ok,diag11Cut26W1R5_ok,diag11Cut26W1R6_ok,diag11Cut26W1R7_ok,diag11Cut26W1R8_ok,diag11Cut26W1R9_ok,diag11Cut26W1R10_ok,diag11Cut26W1R11_ok,diag11Cut26W1R12_ok,diag11Cut26W1R13_ok,diag11Cut26W1R14_ok,diag11Cut26W1R15_ok,diag11Cut26W1R16_ok,diag11Cut26W1R17_ok,diag11Cut26W1R18_ok,diag11Cut26W1R19_ok,diag11Cut26W1R20_ok,diag11Cut26W1R21_ok,diag11Cut26W1R22_ok,diag11Cut26W1R23_ok,diag11Cut26W1R24_ok,diag11Cut26W1R25_ok,diag11Cut26W1R26_ok,diag11Cut26W1R27_ok,diag11Cut26W1R28_ok,diag11Cut26W1R29_ok,diag11Cut26W1R30_ok,diag11Cut26W1R31_ok,diag11Cut26W1R32_ok,diag11Cut26W1R33_ok,diag11Cut26W1R34_ok,diag11Cut26W1R35_ok,diag11Cut26W1R36_ok,diag11Cut26W1R37_ok,diag11Cut26W1R38_ok,diag11Cut26W1R39_ok,diag11Cut26W1R40_ok]
  · decide
  · exact hb
  · exact windows diagonal11Window1 (by simp [diagonal11Family,diagonal11Windows])

theorem diag11Cut26_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag11Cut26Base = 0)
    (windows : diagonal11Family.hits s t) : HasRoot t [[-87,17]] := by
  have h0 := diag11Cut26W1_root hb windows
  exact h0

end E827.FiveAnchor
