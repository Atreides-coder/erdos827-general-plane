module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.RationalPair0And5

@[expose] public section

namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def pair05Cut9Base : Sparse := [([0,4],35),([0,3],381),([0,2],-3914),([0,1],2217),([0,0],3953)]

def pair05Cut9W2R0 : AxisRow := ⟨[([2,2],5),([2,1],138),([2,0],81),([1,2],-138),([1,1],-35),([1,0],57),([0,2],-36),([0,1],-57),([0,0],5)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R0_ok : pair05Cut9W2R0.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R1 : AxisRow := ⟨[([1,0],27),([0,0],-11)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R1_ok : pair05Cut9W2R1.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R2 : AxisRow := ⟨[([0,1],1),([0,0],-1)],[2672],[([0,0],1)],[([0,3],-35),([0,2],-416),([0,1],3498),([0,0],1281)],2672,[]⟩
theorem pair05Cut9W2R2_ok : pair05Cut9W2R2.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R3 : AxisRow := ⟨[([0,1],1),([0,0],1)],[2524],[([0,0],-1)],[([0,3],35),([0,2],346),([0,1],-4260),([0,0],6477)],2524,[]⟩
theorem pair05Cut9W2R3_ok : pair05Cut9W2R3.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R4 : AxisRow := ⟨[([2,4],493),([2,3],405),([2,2],-4508),([2,1],2349),([2,0],2557),([1,4],-963),([1,3],6079),([1,2],-4023),([1,1],-4771),([1,0],990),([0,4],-648),([0,3],558),([0,2],2581),([0,1],-1548),([0,0],-63)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R4_ok : pair05Cut9W2R4.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R5 : AxisRow := ⟨[([4,4],48000),([4,3],-35200),([4,2],-86400),([4,1],35200),([4,0],38400),([3,4],9100),([3,3],-320760),([3,2],230688),([3,1],241272),([3,0],19412),([2,4],472995),([2,3],-391753),([2,2],-360420),([2,1],20271),([2,0],-55797),([1,4],59355),([1,3],35253),([1,2],-120341),([1,1],41535),([1,0],-24122),([0,4],30780),([0,3],25938),([0,2],-20673),([0,1],9812),([0,0],-2385)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R5_ok : pair05Cut9W2R5.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R6 : AxisRow := ⟨[([2,0],80),([1,0],33),([0,0],11)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R6_ok : pair05Cut9W2R6.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R7 : AxisRow := ⟨[([0,2],80),([0,1],33),([0,0],11)],[554832000000],[([0,1],-140009680),([0,0],106545767)],[([0,3],61254235),([0,2],594914956),([0,1],-7611222686),([0,0],12150598459)],554832000000,[]⟩
theorem pair05Cut9W2R7_ok : pair05Cut9W2R7.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R8 : AxisRow := ⟨[([1,0],1),([0,1],-1)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R8_ok : pair05Cut9W2R8.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R9 : AxisRow := ⟨[([2,0],73),([1,0],12),([0,0],7)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R9_ok : pair05Cut9W2R9.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R10 : AxisRow := ⟨[([0,2],5),([0,1],-12),([0,0],11)],[10143000],[([0,1],1585),([0,0],-949)],[([0,3],-11095),([0,2],-140762),([0,1],999632),([0,0],1263127)],10143000,[]⟩
theorem pair05Cut9W2R10_ok : pair05Cut9W2R10.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R11 : AxisRow := ⟨[([0,2],35),([0,1],18),([0,0],11)],[6468750000],[([0,1],-1255730),([0,0],915931)],[([0,3],1255730),([0,2],12107783),([0,1],-157018573),([0,0],258915887)],6468750000,[]⟩
theorem pair05Cut9W2R11_ok : pair05Cut9W2R11.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R12 : AxisRow := ⟨[([2,2],4),([2,1],9),([2,0],-33),([1,2],-9),([1,1],50),([1,0],-9),([0,2],-9),([0,1],9),([0,0],4)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R12_ok : pair05Cut9W2R12.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R13 : AxisRow := ⟨[([4,4],56000),([4,3],-105600),([4,2],71680),([4,1],21120),([4,0],38720),([3,4],95100),([3,3],-699160),([3,2],273888),([3,1],126872),([3,0],24612),([2,4],722120),([2,3],-481353),([2,2],-166110),([2,1],-4689),([2,0],-33632),([1,4],156105),([1,3],-20647),([1,2],-63141),([1,1],24635),([1,0],-15672),([0,4],40905),([0,3],14238),([0,2],-11443),([0,1],6432),([0,0],-1540)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R13_ok : pair05Cut9W2R13.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R14 : AxisRow := ⟨[([2,2],80),([2,1],2208),([2,0],1296),([1,2],33),([1,1],630),([1,0],441),([0,2],11),([0,1],93),([0,0],108)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R14_ok : pair05Cut9W2R14.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R15 : AxisRow := ⟨[([0,3],4),([0,2],57),([0,1],10),([0,0],9)],[3522509395200],[([0,2],-39026396),([0,1],-498502171),([0,0],713060127)],[([0,3],341480965),([0,2],3213054464),([0,1],-43584001334),([0,0],78198079241)],3522509395200,[]⟩
theorem pair05Cut9W2R15_ok : pair05Cut9W2R15.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R16 : AxisRow := ⟨[([1,3],4),([1,2],-3),([1,1],-46),([1,0],-3),([0,3],3),([0,2],54),([0,1],3),([0,0],4)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R16_ok : pair05Cut9W2R16.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R17 : AxisRow := ⟨[([2,2],2555),([2,1],67602),([2,0],40419),([1,2],420),([1,1],21528),([1,0],10116),([0,2],245),([0,1],3198),([0,0],2781)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R17_ok : pair05Cut9W2R17.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R18 : AxisRow := ⟨[([0,3],5),([0,2],51),([0,1],-1),([0,0],9)],[1421325720000],[([0,2],-15120455),([0,1],-125750656),([0,0],294068043)],[([0,3],105843185),([0,2],952832776),([0,1],-14010294166),([0,0],28763860669)],1421325720000,[]⟩
theorem pair05Cut9W2R18_ok : pair05Cut9W2R18.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R19 : AxisRow := ⟨[([1,3],12),([1,2],-9),([1,1],-63),([1,0],16),([0,3],9),([0,2],87),([0,1],-16),([0,0],12)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R19_ok : pair05Cut9W2R19.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R20 : AxisRow := ⟨[([4,6],56000),([4,5],403200),([4,4],-1520960),([4,3],2408448),([4,2],1644608),([4,1],327936),([4,0],350784),([3,6],95100),([3,5],1729040),([3,4],-10619412),([3,3],-6313600),([3,2],1090836),([3,1],578160),([3,0],258948),([2,6],722120),([2,5],9232467),([2,4],3303192),([2,3],-1781550),([2,2],-696860),([2,1],55059),([2,0],-143100),([1,6],156105),([1,5],3005783),([1,4],707082),([1,3],293006),([1,2],-389331),([1,1],188523),([1,0],-80208),([0,6],40905),([0,5],478368),([0,4],262310),([0,3],181044),([0,2],-72487),([0,1],42564),([0,0],-7776)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R20_ok : pair05Cut9W2R20.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R21 : AxisRow := ⟨[([1,1],3),([1,0],1),([0,1],1)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R21_ok : pair05Cut9W2R21.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R22 : AxisRow := ⟨[([3,1],4),([3,0],108),([2,1],-108),([2,0],88),([1,1],-80),([1,0],21),([0,1],-21),([0,0],4)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R22_ok : pair05Cut9W2R22.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R23 : AxisRow := ⟨[([2,0],27),([1,0],-172),([0,0],-27)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R23_ok : pair05Cut9W2R23.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R24 : AxisRow := ⟨[([2,4],48000),([2,3],-35200),([2,2],-86400),([2,1],35200),([2,0],38400),([1,4],10700),([1,3],2640),([1,2],-47288),([1,1],11088),([1,0],9548),([0,4],-225),([0,3],8030),([0,2],-20616),([0,1],2266),([0,0],561)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R24_ok : pair05Cut9W2R24.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R25 : AxisRow := ⟨[([4,4],157760),([4,3],129600),([4,2],-1442560),([4,1],751680),([4,0],818240),([3,4],-259932),([3,3],1977680),([3,2],-1698024),([3,1],-1338800),([3,0],592548),([2,4],-287512),([2,3],734505),([2,2],466486),([2,1],-1057695),([2,0],159848),([1,4],-61569),([1,3],78935),([1,2],341637),([1,1],-338795),([1,0],30096),([0,4],-81),([0,3],-32310),([0,2],116723),([0,1],-42840),([0,0],2844)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R25_ok : pair05Cut9W2R25.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R26 : AxisRow := ⟨[([3,2],40),([3,0],-40),([2,2],12),([2,1],-263),([2,0],-9),([1,2],383),([1,1],-30),([1,0],63),([0,2],63),([0,1],-23),([0,0],12)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R26_ok : pair05Cut9W2R26.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R27 : AxisRow := ⟨[([1,3],4),([1,2],57),([1,1],10),([1,0],9),([0,3],-57),([0,2],-2),([0,1],-9),([0,0],4)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R27_ok : pair05Cut9W2R27.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R28 : AxisRow := ⟨[([2,2],91005),([2,1],89438),([2,0],18741),([1,2],45820),([1,1],27432),([1,0],7324),([0,2],-1005),([0,1],4562),([0,0],459)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R28_ok : pair05Cut9W2R28.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R29 : AxisRow := ⟨[([0,3],15),([0,2],9),([0,1],-99),([0,0],11)],[49625000000],[([0,2],-2775105),([0,1],-3533328),([0,0],12380589)],[([0,3],6475245),([0,2],74846952),([0,1],-665430462),([0,0],62230153)],49625000000,[]⟩
theorem pair05Cut9W2R29_ok : pair05Cut9W2R29.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R30 : AxisRow := ⟨[([2,6],94580),([2,5],56733),([2,4],-762284),([2,3],345966),([2,2],409072),([2,1],133053),([2,0],66176),([1,6],-166005),([1,5],1018937),([1,4],-499926),([1,3],-957006),([1,2],-184497),([1,1],-96443),([1,0],30924),([0,6],-65205),([0,5],-58608),([0,4],649934),([0,3],-45876),([0,2],38243),([0,1],-24948),([0,0],2844)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R30_ok : pair05Cut9W2R30.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R31 : AxisRow := ⟨[([2,3],60),([2,2],36),([2,1],-396),([2,0],44),([1,3],-20),([1,2],471),([1,1],-95),([1,0],96),([0,3],45),([0,2],83),([0,1],-36),([0,0],16)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R31_ok : pair05Cut9W2R31.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R32 : AxisRow := ⟨[([4,2],2555),([4,1],67602),([4,0],40419),([3,2],-67182),([3,1],2428),([3,0],38514),([2,2],-37492),([2,1],-24000),([2,0],12608),([1,2],-13674),([1,1],-10472),([1,0],2322),([0,2],909),([0,1],-1902),([0,0],245)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R32_ok : pair05Cut9W2R32.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R33 : AxisRow := ⟨[([2,6],875),([2,5],6300),([2,4],-23765),([2,3],37632),([2,2],25697),([2,1],5124),([2,0],5481),([1,6],-7950),([1,5],20785),([1,4],-37647),([1,3],-8758),([1,2],9060),([1,1],-8843),([1,0],3657),([0,6],5850),([0,5],-2955),([0,4],-13219),([0,3],-15174),([0,2],5692),([0,1],-3327),([0,0],605)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R33_ok : pair05Cut9W2R33.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R34 : AxisRow := ⟨[([2,3],12),([2,2],-9),([2,1],-63),([2,0],16),([1,3],-7),([1,2],99),([1,1],-57),([1,0],-51),([0,3],-12),([0,2],9),([0,1],63),([0,0],-16)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R34_ok : pair05Cut9W2R34.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R35 : AxisRow := ⟨[([3,3],20),([3,2],204),([3,1],-4),([3,0],36),([2,3],-216),([2,2],89),([2,1],87),([2,0],20),([1,3],-49),([1,2],-123),([1,1],17),([1,0],-21),([0,3],-24),([0,2],-25),([0,1],9),([0,0],-4)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R35_ok : pair05Cut9W2R35.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R36 : AxisRow := ⟨[([1,2],105),([1,1],22),([1,0],-111),([0,2],35),([0,1],-66),([0,0],-17)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R36_ok : pair05Cut9W2R36.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R37 : AxisRow := ⟨[([3,2],355),([3,1],594),([3,0],-2437),([2,2],-609),([2,1],3758),([2,0],-1053),([1,2],-611),([1,1],1194),([1,0],-103),([0,2],-171),([0,1],458),([0,0],-15)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R37_ok : pair05Cut9W2R37.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R38 : AxisRow := ⟨[([3,2],105),([3,1],22),([3,0],-111),([2,2],13),([2,1],-726),([2,0],-39),([1,2],1047),([1,1],-98),([1,0],171),([0,2],207),([0,1],-66),([0,0],35)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R38_ok : pair05Cut9W2R38.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R39 : AxisRow := ⟨[([1,4],11),([1,3],15),([1,2],-66),([1,1],3),([1,0],-11),([0,4],-18),([0,3],88),([0,2],-9),([0,1],22),([0,0],-3)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R39_ok : pair05Cut9W2R39.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R40 : AxisRow := ⟨[([2,4],100),([2,3],-360),([2,2],-672),([2,1],1512),([2,0],-68),([1,4],195),([1,3],727),([1,2],-1746),([1,1],427),([1,0],-291),([0,4],90),([0,3],-96),([0,2],-369),([0,1],126),([0,0],-55)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R40_ok : pair05Cut9W2R40.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2R41 : AxisRow := ⟨[([3,4],880),([3,3],1200),([3,2],-5280),([3,1],240),([3,0],-880),([2,4],-1401),([2,3],8210),([2,2],-792),([2,1],-1570),([2,0],-351),([1,4],-824),([1,3],540),([1,2],3432),([1,1],-420),([1,0],536),([0,4],-279),([0,3],590),([0,2],792),([0,1],-190),([0,0],111)],[3953,2217,-3914,381,35],[([0,0],1)],[],1,[[3953,2217,-3914,381,35]]⟩
theorem pair05Cut9W2R41_ok : pair05Cut9W2R41.valid true pair05Cut9Base = true := by decide +kernel
def pair05Cut9W2Pool : List Coeffs := [[3953,2217,-3914,381,35]]
def pair05Cut9W2Rows : List AxisRow := [pair05Cut9W2R0,pair05Cut9W2R1,pair05Cut9W2R2,pair05Cut9W2R3,pair05Cut9W2R4,pair05Cut9W2R5,pair05Cut9W2R6,pair05Cut9W2R7,pair05Cut9W2R8,pair05Cut9W2R9,pair05Cut9W2R10,pair05Cut9W2R11,pair05Cut9W2R12,pair05Cut9W2R13,pair05Cut9W2R14,pair05Cut9W2R15,pair05Cut9W2R16,pair05Cut9W2R17,pair05Cut9W2R18,pair05Cut9W2R19,pair05Cut9W2R20,pair05Cut9W2R21,pair05Cut9W2R22,pair05Cut9W2R23,pair05Cut9W2R24,pair05Cut9W2R25,pair05Cut9W2R26,pair05Cut9W2R27,pair05Cut9W2R28,pair05Cut9W2R29,pair05Cut9W2R30,pair05Cut9W2R31,pair05Cut9W2R32,pair05Cut9W2R33,pair05Cut9W2R34,pair05Cut9W2R35,pair05Cut9W2R36,pair05Cut9W2R37,pair05Cut9W2R38,pair05Cut9W2R39,pair05Cut9W2R40,pair05Cut9W2R41]
theorem pair05Cut9W2_root {s t : ℝ} (hb : eval (coordinateAssignment s t) pair05Cut9Base = 0)
    (windows : rational0And5Family.hits s t) : HasRoot t pair05Cut9W2Pool := by
  apply axis_window_sound (second := true) (base := pair05Cut9Base) (pool := pair05Cut9W2Pool) (rows := pair05Cut9W2Rows) (g := rational0And5Window2.candidates rational0And5Guards) (s := s) (t := t)
  · decide
  · simp only [pair05Cut9W2Rows,List.all_cons,List.all_nil,Bool.true_and,pair05Cut9W2R0_ok,pair05Cut9W2R1_ok,pair05Cut9W2R2_ok,pair05Cut9W2R3_ok,pair05Cut9W2R4_ok,pair05Cut9W2R5_ok,pair05Cut9W2R6_ok,pair05Cut9W2R7_ok,pair05Cut9W2R8_ok,pair05Cut9W2R9_ok,pair05Cut9W2R10_ok,pair05Cut9W2R11_ok,pair05Cut9W2R12_ok,pair05Cut9W2R13_ok,pair05Cut9W2R14_ok,pair05Cut9W2R15_ok,pair05Cut9W2R16_ok,pair05Cut9W2R17_ok,pair05Cut9W2R18_ok,pair05Cut9W2R19_ok,pair05Cut9W2R20_ok,pair05Cut9W2R21_ok,pair05Cut9W2R22_ok,pair05Cut9W2R23_ok,pair05Cut9W2R24_ok,pair05Cut9W2R25_ok,pair05Cut9W2R26_ok,pair05Cut9W2R27_ok,pair05Cut9W2R28_ok,pair05Cut9W2R29_ok,pair05Cut9W2R30_ok,pair05Cut9W2R31_ok,pair05Cut9W2R32_ok,pair05Cut9W2R33_ok,pair05Cut9W2R34_ok,pair05Cut9W2R35_ok,pair05Cut9W2R36_ok,pair05Cut9W2R37_ok,pair05Cut9W2R38_ok,pair05Cut9W2R39_ok,pair05Cut9W2R40_ok,pair05Cut9W2R41_ok]
  · decide
  · exact hb
  · exact windows rational0And5Window2 (by simp [rational0And5Family,rational0And5Windows])

theorem pair05Cut9_root {s t : ℝ} (hb : eval (coordinateAssignment s t) pair05Cut9Base = 0)
    (windows : rational0And5Family.hits s t) : HasRoot t [[3953,2217,-3914,381,35]] := by
  have h0 := pair05Cut9W2_root hb windows
  exact h0

end E827.FiveAnchor
