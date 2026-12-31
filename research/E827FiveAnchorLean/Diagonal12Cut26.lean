module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.DiagonalCircle12

@[expose] public section

namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def diag12Cut26Base : Sparse := [([0,1],17),([0,0],-168)]

def diag12Cut26W1R0 : AxisRow := ⟨[([2,0],54),([1,0],-145),([0,0],-391)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R0_ok : diag12Cut26W1R0.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R1 : AxisRow := ⟨[([0,1],1),([0,0],-11)],[19],[([0,0],1)],[([0,0],-17)],19,[]⟩
theorem diag12Cut26W1R1_ok : diag12Cut26W1R1.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R2 : AxisRow := ⟨[([4,4],162),([4,3],-4860),([4,2],8586),([4,1],417960),([4,0],-2013498),([3,4],540),([3,3],-19440),([3,2],123390),([3,1],979290),([3,0],-7128405),([2,4],614),([2,3],-34080),([2,2],560862),([2,1],-2347920),([2,0],-321651),([1,4],540),([1,3],-41440),([1,2],979440),([1,1],-7863210),([1,0],19732545),([0,4],452),([0,3],-27120),([0,2],581526),([0,1],-5271480),([0,0],16211097)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R2_ok : diag12Cut26W1R2.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R3 : AxisRow := ⟨[([1,0],1),([0,0],-5)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R3_ok : diag12Cut26W1R3.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R4 : AxisRow := ⟨[([0,1],1),([0,0],4)],[236],[([0,0],-1)],[([0,0],17)],236,[]⟩
theorem diag12Cut26W1R4_ok : diag12Cut26W1R4.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R5 : AxisRow := ⟨[([2,1],1),([2,0],9),([1,0],-20),([0,1],1),([0,0],-21)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R5_ok : diag12Cut26W1R5.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R6 : AxisRow := ⟨[([4,4],37),([4,3],-1295),([4,2],12036),([4,1],-79380),([4,0],317952),([3,4],-310),([3,3],10110),([3,2],-73960),([3,1],293640),([3,0],-794880),([2,4],714),([2,3],-19900),([2,2],5112),([2,1],2110000),([2,0],-10507776),([1,4],-310),([1,3],6610),([1,2],230840),([1,1],-6276360),([1,0],25752320),([0,4],677),([0,3],-44005),([0,2],965076),([0,1],-8136220),([0,0],23670272)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R6_ok : diag12Cut26W1R6.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R7 : AxisRow := ⟨[([1,1],3),([1,0],18),([0,1],4),([0,0],39)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R7_ok : diag12Cut26W1R7.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R8 : AxisRow := ⟨[([3,0],48),([2,0],-171),([1,0],-187),([0,0],224)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R8_ok : diag12Cut26W1R8.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R9 : AxisRow := ⟨[([2,4],117),([2,3],-4095),([2,2],37926),([2,1],-41580),([2,0],-318168),([1,4],312),([1,3],-10920),([1,2],84261),([1,1],172620),([1,0],-2039148),([0,4],208),([0,3],-7280),([0,2],41799),([0,1],356580),([0,0],-2373732)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R9_ok : diag12Cut26W1R9.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R10 : AxisRow := ⟨[([3,2],3),([3,1],-9),([3,0],-162),([2,2],4),([2,1],-57),([2,0],-261),([1,2],3),([1,1],-179),([1,0],843),([0,2],4),([0,1],-117),([0,0],954)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R10_ok : diag12Cut26W1R10.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R11 : AxisRow := ⟨[([3,0],42),([2,0],-159),([1,0],-248),([0,0],121)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R11_ok : diag12Cut26W1R11.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R12 : AxisRow := ⟨[([2,2],9),([2,1],-180),([2,0],-144),([1,2],24),([1,1],-480),([1,0],-1464),([0,2],16),([0,1],-320),([0,0],-1896)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R12_ok : diag12Cut26W1R12.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R13 : AxisRow := ⟨[([3,1],3),([3,0],18),([2,1],4),([2,0],-21),([1,1],3),([1,0],-152),([0,1],4),([0,0],-81)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R13_ok : diag12Cut26W1R13.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R14 : AxisRow := ⟨[([6,4],333),([6,3],-11655),([6,2],130374),([6,1],-903420),([6,0],3266568),([5,4],-1902),([5,3],59910),([5,2],-540051),([5,1],2209140),([5,0],-2830572),([4,4],-422),([4,3],42820),([4,2],-1192881),([4,1],19365780),([4,0],-91662372),([3,4],9386),([3,3],-256350),([3,2],1053338),([3,1],5382000),([3,0],-65368824),([2,4],10077),([2,3],-555805),([2,2],13497636),([2,1],-179010620),([2,0],682523712),([1,4],11288),([1,3],-950360),([1,2],27602489),([1,1],-317061540),([1,0],1125706148),([0,4],10832),([0,3],-704080),([0,2],15277191),([0,1],-124469020),([0,0],329021852)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R14_ok : diag12Cut26W1R14.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R15 : AxisRow := ⟨[([4,2],405),([4,1],-6075),([4,0],-144342),([3,2],-3150),([3,1],47250),([3,0],643545),([2,2],-715),([2,1],10725),([2,0],1144611),([1,2],26600),([1,1],-399000),([1,0],-4559805),([0,2],28880),([0,1],-433200),([0,0],-6741297)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R15_ok : diag12Cut26W1R15.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R16 : AxisRow := ⟨[([0,1],1),([0,0],54)],[1086],[([0,0],-1)],[([0,0],17)],1086,[]⟩
theorem diag12Cut26W1R16_ok : diag12Cut26W1R16.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R17 : AxisRow := ⟨[([2,1],9),([2,0],54),([1,1],-15),([1,0],675),([0,1],-46),([0,0],969)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R17_ok : diag12Cut26W1R17.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R18 : AxisRow := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-14),([1,1],210),([1,0],5904),([0,2],49),([0,1],-735),([0,0],-11484)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R18_ok : diag12Cut26W1R18.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R19 : AxisRow := ⟨[([4,4],44),([4,3],-2940),([4,2],62622),([4,1],-550260),([4,0],1916784),([3,4],-345),([3,3],20345),([3,2],-397620),([3,1],3036780),([3,0],-8112960),([2,4],18),([2,3],-125),([2,2],-28876),([2,1],2323500),([2,0],-21472992),([1,4],2655),([1,3],-120405),([1,2],1833980),([1,1],-13868220),([1,0],44821440),([0,4],1224),([0,3],-107235),([0,2],3232502),([0,1],-42034440),([0,0],225802224)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R19_ok : diag12Cut26W1R19.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R20 : AxisRow := ⟨[([2,2],9),([2,0],-972),([1,2],-35),([1,1],325),([1,0],1050),([0,2],-76),([0,1],325),([0,0],5478)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R20_ok : diag12Cut26W1R20.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R21 : AxisRow := ⟨[([4,2],9),([4,1],45),([4,0],-1026),([3,2],-35),([3,1],-30),([3,0],1395),([2,2],-67),([2,1],420),([2,0],7218),([1,2],-35),([1,1],2720),([1,0],-10905),([0,2],-76),([0,1],2225),([0,0],-18006)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R21_ok : diag12Cut26W1R21.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R22 : AxisRow := ⟨[([3,0],54),([2,0],-233),([1,0],-576),([0,0],-73)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R22_ok : diag12Cut26W1R22.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R23 : AxisRow := ⟨[([4,2],405),([4,1],-8100),([4,0],-89424),([3,2],-3150),([3,1],63000),([3,0],269640),([2,2],-715),([2,1],14300),([2,0],948792),([1,2],26600),([1,1],-532000),([1,0],-1499560),([0,2],28880),([0,1],-577600),([0,0],-3219784)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R23_ok : diag12Cut26W1R23.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R24 : AxisRow := ⟨[([6,2],405),([6,1],-6075),([6,0],-144342),([5,2],-3150),([5,1],39150),([5,0],875853),([4,2],-310),([4,1],55500),([4,0],-145017),([3,2],23450),([3,1],-242950),([3,0],-7154814),([2,2],28165),([2,1],-933025),([2,0],4985832),([1,2],26600),([1,1],-1774600),([1,0],27736033),([0,2],28880),([0,1],-1299600),([0,0],14499607)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R24_ok : diag12Cut26W1R24.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R25 : AxisRow := ⟨[([4,2],9),([4,0],324),([3,2],-35),([3,1],145),([3,0],-30),([2,2],-67),([2,1],755),([2,0],-19282),([1,2],-35),([1,1],2895),([1,0],-42330),([0,2],-76),([0,1],2605),([0,0],-16106)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R25_ok : diag12Cut26W1R25.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R26 : AxisRow := ⟨[([2,2],9),([2,1],-720),([2,0],5076),([1,2],65),([1,1],-2715),([1,0],19530),([0,2],74),([0,1],-2355),([0,0],17406)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R26_ok : diag12Cut26W1R26.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R27 : AxisRow := ⟨[([2,4],13),([2,3],-455),([2,2],-4536),([2,1],142380),([2,0],-652752),([1,4],-182),([1,3],6370),([1,2],-1496),([1,1],-901320),([1,0],4552128),([0,4],637),([0,3],-22295),([0,2],132736),([0,1],1012620),([0,0],-6936048)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R27_ok : diag12Cut26W1R27.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R28 : AxisRow := ⟨[([0,1],7),([0,0],-12)],[972],[([0,0],-7)],[([0,0],17)],972,[]⟩
theorem diag12Cut26W1R28_ok : diag12Cut26W1R28.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R29 : AxisRow := ⟨[([2,3],4),([2,2],156),([2,1],-2934),([2,0],16524),([1,3],39),([1,2],-1679),([1,1],19596),([1,0],-72756),([0,3],56),([0,2],-2291),([0,1],26694),([0,0],-95184)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R29_ok : diag12Cut26W1R29.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R30 : AxisRow := ⟨[([2,2],16),([2,1],-240),([2,0],1224),([1,2],-65),([1,1],590),([1,0],-1680),([0,2],-49),([0,1],2270),([0,0],-18456)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R30_ok : diag12Cut26W1R30.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R31 : AxisRow := ⟨[([6,4],162),([6,3],-4860),([6,2],-88614),([6,1],1875960),([6,0],-7480998),([5,4],-1728),([5,3],48600),([5,2],197586),([5,1],-6816150),([5,0],24705567),([4,4],992),([4,3],-60),([4,2],571716),([4,1],-17447940),([4,0],88294617),([3,4],18404),([3,3],-516880),([3,2],-5718),([3,1],48206880),([3,0],-179661186),([2,4],22978),([2,3],-1116880),([2,2],13744404),([2,1],-8542620),([2,0],-224977932),([1,4],20132),([1,3],-1650880),([1,2],39917596),([1,1],-307758570),([1,0],725179347),([0,4],22148),([0,3],-1328880),([0,2],28492774),([0,1],-258542520),([0,0],787143753)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R31_ok : diag12Cut26W1R31.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R32 : AxisRow := ⟨[([4,4],324),([4,3],-17820),([4,2],352917),([4,1],-2833380),([4,0],7359984),([3,4],1080),([3,3],-49680),([3,2],863730),([3,1],-7008120),([3,0],16203240),([2,4],-772),([2,3],76440),([2,2],-1958211),([2,1],16507260),([2,0],-60606792),([1,4],-4920),([1,3],313820),([1,2],-6805920),([1,1],58196880),([1,0],-194148360),([0,4],-3596),([0,3],218960),([0,2],-4630128),([0,1],40501440),([0,0],-136600776)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R32_ok : diag12Cut26W1R32.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R33 : AxisRow := ⟨[([3,1],9),([3,0],54),([2,1],72),([2,0],-423),([1,1],79),([1,0],-876),([0,1],-18),([0,0],-63)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R33_ok : diag12Cut26W1R33.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R34 : AxisRow := ⟨[([4,2],45),([4,1],-1008),([4,0],5940),([3,2],-35),([3,1],1365),([3,0],-7110),([2,2],-725),([2,1],12999),([2,0],-81810),([1,2],-535),([1,1],5915),([1,0],-44610),([0,2],430),([0,1],-8743),([0,0],52950)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R34_ok : diag12Cut26W1R34.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R35 : AxisRow := ⟨[([1,1],1),([1,0],16),([0,1],-7),([0,0],-32)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R35_ok : diag12Cut26W1R35.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R36 : AxisRow := ⟨[([3,1],1),([3,0],21),([2,1],-7),([2,0],-87),([1,1],1),([1,0],131),([0,1],-7),([0,0],143)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R36_ok : diag12Cut26W1R36.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R37 : AxisRow := ⟨[([3,2],1),([3,1],7),([3,0],6),([2,2],-7),([2,1],11),([2,0],-82),([1,2],1),([1,1],117),([1,0],-2934),([0,2],-7),([0,1],241),([0,0],-1502)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R37_ok : diag12Cut26W1R37.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R38 : AxisRow := ⟨[([2,1],17),([2,0],-168),([1,1],-70),([1,0],400),([0,1],-23),([0,0],952)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R38_ok : diag12Cut26W1R38.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1R39 : AxisRow := ⟨[([3,1],11),([3,0],-174),([2,1],-37),([2,0],738),([1,1],-59),([1,0],-194),([0,1],53),([0,0],-722)],[-168,17],[([0,0],1)],[],1,[[-168,17]]⟩
theorem diag12Cut26W1R39_ok : diag12Cut26W1R39.valid true diag12Cut26Base = true := by decide +kernel
def diag12Cut26W1Pool : List Coeffs := [[-168,17]]
def diag12Cut26W1Rows : List AxisRow := [diag12Cut26W1R0,diag12Cut26W1R1,diag12Cut26W1R2,diag12Cut26W1R3,diag12Cut26W1R4,diag12Cut26W1R5,diag12Cut26W1R6,diag12Cut26W1R7,diag12Cut26W1R8,diag12Cut26W1R9,diag12Cut26W1R10,diag12Cut26W1R11,diag12Cut26W1R12,diag12Cut26W1R13,diag12Cut26W1R14,diag12Cut26W1R15,diag12Cut26W1R16,diag12Cut26W1R17,diag12Cut26W1R18,diag12Cut26W1R19,diag12Cut26W1R20,diag12Cut26W1R21,diag12Cut26W1R22,diag12Cut26W1R23,diag12Cut26W1R24,diag12Cut26W1R25,diag12Cut26W1R26,diag12Cut26W1R27,diag12Cut26W1R28,diag12Cut26W1R29,diag12Cut26W1R30,diag12Cut26W1R31,diag12Cut26W1R32,diag12Cut26W1R33,diag12Cut26W1R34,diag12Cut26W1R35,diag12Cut26W1R36,diag12Cut26W1R37,diag12Cut26W1R38,diag12Cut26W1R39]
theorem diag12Cut26W1_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag12Cut26Base = 0)
    (windows : diagonal12Family.hits s t) : HasRoot t diag12Cut26W1Pool := by
  apply axis_window_sound (second := true) (base := diag12Cut26Base) (pool := diag12Cut26W1Pool) (rows := diag12Cut26W1Rows) (g := diagonal12Window1.candidates diagonal12Guards) (s := s) (t := t)
  · decide
  · simp only [diag12Cut26W1Rows,List.all_cons,List.all_nil,Bool.true_and,diag12Cut26W1R0_ok,diag12Cut26W1R1_ok,diag12Cut26W1R2_ok,diag12Cut26W1R3_ok,diag12Cut26W1R4_ok,diag12Cut26W1R5_ok,diag12Cut26W1R6_ok,diag12Cut26W1R7_ok,diag12Cut26W1R8_ok,diag12Cut26W1R9_ok,diag12Cut26W1R10_ok,diag12Cut26W1R11_ok,diag12Cut26W1R12_ok,diag12Cut26W1R13_ok,diag12Cut26W1R14_ok,diag12Cut26W1R15_ok,diag12Cut26W1R16_ok,diag12Cut26W1R17_ok,diag12Cut26W1R18_ok,diag12Cut26W1R19_ok,diag12Cut26W1R20_ok,diag12Cut26W1R21_ok,diag12Cut26W1R22_ok,diag12Cut26W1R23_ok,diag12Cut26W1R24_ok,diag12Cut26W1R25_ok,diag12Cut26W1R26_ok,diag12Cut26W1R27_ok,diag12Cut26W1R28_ok,diag12Cut26W1R29_ok,diag12Cut26W1R30_ok,diag12Cut26W1R31_ok,diag12Cut26W1R32_ok,diag12Cut26W1R33_ok,diag12Cut26W1R34_ok,diag12Cut26W1R35_ok,diag12Cut26W1R36_ok,diag12Cut26W1R37_ok,diag12Cut26W1R38_ok,diag12Cut26W1R39_ok]
  · decide
  · exact hb
  · exact windows diagonal12Window1 (by simp [diagonal12Family,diagonal12Windows])

theorem diag12Cut26_root {s t : ℝ} (hb : eval (coordinateAssignment s t) diag12Cut26Base = 0)
    (windows : diagonal12Family.hits s t) : HasRoot t [[-168,17]] := by
  have h0 := diag12Cut26W1_root hb windows
  exact h0

end E827.FiveAnchor
