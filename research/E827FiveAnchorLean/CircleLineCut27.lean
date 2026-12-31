module

public import E827FiveAnchorLean.ModularWindowCut
public import E827FiveAnchorLean.SupportCircleLine

@[expose] public section

namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def cut27Base : Sparse := [([0,1],7),([0,0],-12)]

def cut27W7R0 : AxisRow := ⟨[([1,0],11),([0,0],-6)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R0_ok : cut27W7R0.valid true cut27Base = true := by decide +kernel
def cut27W7R1 : AxisRow := ⟨[([0,1],1),([0,0],-1)],[5],[([0,0],-1)],[([0,0],7)],5,[]⟩
theorem cut27W7R1_ok : cut27W7R1.valid true cut27Base = true := by decide +kernel
def cut27W7R2 : AxisRow := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R2_ok : cut27W7R2.valid true cut27Base = true := by decide +kernel
def cut27W7R3 : AxisRow := ⟨[([0,1],1),([0,0],-16)],[100],[([0,0],1)],[([0,0],-7)],100,[]⟩
theorem cut27W7R3_ok : cut27W7R3.valid true cut27Base = true := by decide +kernel
def cut27W7R4 : AxisRow := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R4_ok : cut27W7R4.valid true cut27Base = true := by decide +kernel
def cut27W7R5 : AxisRow := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R5_ok : cut27W7R5.valid true cut27Base = true := by decide +kernel
def cut27W7R6 : AxisRow := ⟨[([2,0],7),([1,0],-3),([0,0],1)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R6_ok : cut27W7R6.valid true cut27Base = true := by decide +kernel
def cut27W7R7 : AxisRow := ⟨[([0,2],1),([0,1],20),([0,0],119)],[7655],[([0,1],-7),([0,0],-152)],[([0,0],49)],7655,[]⟩
theorem cut27W7R7_ok : cut27W7R7.valid true cut27Base = true := by decide +kernel
def cut27W7R8 : AxisRow := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R8_ok : cut27W7R8.valid true cut27Base = true := by decide +kernel
def cut27W7R9 : AxisRow := ⟨[([2,0],29),([1,0],-15),([0,0],8)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R9_ok : cut27W7R9.valid true cut27Base = true := by decide +kernel
def cut27W7R10 : AxisRow := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],[958602600],[([0,3],-12691),([0,2],-85211),([0,1],1573726),([0,0],12185196)],[([0,0],2401)],958602600,[]⟩
theorem cut27W7R10_ok : cut27W7R10.valid true cut27Base = true := by decide +kernel
def cut27W7R11 : AxisRow := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R11_ok : cut27W7R11.valid true cut27Base = true := by decide +kernel
def cut27W7R12 : AxisRow := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R12_ok : cut27W7R12.valid true cut27Base = true := by decide +kernel
def cut27W7R13 : AxisRow := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R13_ok : cut27W7R13.valid true cut27Base = true := by decide +kernel
def cut27W7R14 : AxisRow := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R14_ok : cut27W7R14.valid true cut27Base = true := by decide +kernel
def cut27W7R15 : AxisRow := ⟨[([0,1],13),([0,0],162)],[1290],[([0,0],-13)],[([0,0],7)],1290,[]⟩
theorem cut27W7R15_ok : cut27W7R15.valid true cut27Base = true := by decide +kernel
def cut27W7R16 : AxisRow := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R16_ok : cut27W7R16.valid true cut27Base = true := by decide +kernel
def cut27W7R17 : AxisRow := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R17_ok : cut27W7R17.valid true cut27Base = true := by decide +kernel
def cut27W7R18 : AxisRow := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R18_ok : cut27W7R18.valid true cut27Base = true := by decide +kernel
def cut27W7R19 : AxisRow := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R19_ok : cut27W7R19.valid true cut27Base = true := by decide +kernel
def cut27W7R20 : AxisRow := ⟨[([2,0],3),([1,0],1),([0,0],-3)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R20_ok : cut27W7R20.valid true cut27Base = true := by decide +kernel
def cut27W7R21 : AxisRow := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R21_ok : cut27W7R21.valid true cut27Base = true := by decide +kernel
def cut27W7R22 : AxisRow := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R22_ok : cut27W7R22.valid true cut27Base = true := by decide +kernel
def cut27W7R23 : AxisRow := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R23_ok : cut27W7R23.valid true cut27Base = true := by decide +kernel
def cut27W7R24 : AxisRow := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R24_ok : cut27W7R24.valid true cut27Base = true := by decide +kernel
def cut27W7R25 : AxisRow := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R25_ok : cut27W7R25.valid true cut27Base = true := by decide +kernel
def cut27W7R26 : AxisRow := ⟨[([0,1],17),([0,0],-87)],[405],[([0,0],17)],[([0,0],-7)],405,[]⟩
theorem cut27W7R26_ok : cut27W7R26.valid true cut27Base = true := by decide +kernel
def cut27W7R27 : AxisRow := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R27_ok : cut27W7R27.valid true cut27Base = true := by decide +kernel
def cut27W7R28 : AxisRow := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R28_ok : cut27W7R28.valid true cut27Base = true := by decide +kernel
def cut27W7R29 : AxisRow := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R29_ok : cut27W7R29.valid true cut27Base = true := by decide +kernel
def cut27W7R30 : AxisRow := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R30_ok : cut27W7R30.valid true cut27Base = true := by decide +kernel
def cut27W7R31 : AxisRow := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R31_ok : cut27W7R31.valid true cut27Base = true := by decide +kernel
def cut27W7R32 : AxisRow := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R32_ok : cut27W7R32.valid true cut27Base = true := by decide +kernel
def cut27W7R33 : AxisRow := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R33_ok : cut27W7R33.valid true cut27Base = true := by decide +kernel
def cut27W7R34 : AxisRow := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R34_ok : cut27W7R34.valid true cut27Base = true := by decide +kernel
def cut27W7R35 : AxisRow := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R35_ok : cut27W7R35.valid true cut27Base = true := by decide +kernel
def cut27W7R36 : AxisRow := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R36_ok : cut27W7R36.valid true cut27Base = true := by decide +kernel
def cut27W7R37 : AxisRow := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R37_ok : cut27W7R37.valid true cut27Base = true := by decide +kernel
def cut27W7R38 : AxisRow := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],[-12,7],[([0,0],1)],[],1,[[-12,7]]⟩
theorem cut27W7R38_ok : cut27W7R38.valid true cut27Base = true := by decide +kernel
def cut27W7Pool : List Coeffs := [[-12,7]]
def cut27W7Rows : List AxisRow := [cut27W7R0,cut27W7R1,cut27W7R2,cut27W7R3,cut27W7R4,cut27W7R5,cut27W7R6,cut27W7R7,cut27W7R8,cut27W7R9,cut27W7R10,cut27W7R11,cut27W7R12,cut27W7R13,cut27W7R14,cut27W7R15,cut27W7R16,cut27W7R17,cut27W7R18,cut27W7R19,cut27W7R20,cut27W7R21,cut27W7R22,cut27W7R23,cut27W7R24,cut27W7R25,cut27W7R26,cut27W7R27,cut27W7R28,cut27W7R29,cut27W7R30,cut27W7R31,cut27W7R32,cut27W7R33,cut27W7R34,cut27W7R35,cut27W7R36,cut27W7R37,cut27W7R38]
theorem cut27W7_root {s t : ℝ} (hb : eval (coordinateAssignment s t) cut27Base = 0)
    (windows : CircleLineHits s t) : HasRoot t cut27W7Pool := by
  apply axis_window_sound (second := true) (base := cut27Base) (pool := cut27W7Pool) (rows := cut27W7Rows) (g := circleLineWindow7.candidates circleLineGuards) (s := s) (t := t)
  · decide
  · simp only [cut27W7Rows,List.all_cons,List.all_nil,Bool.true_and,cut27W7R0_ok,cut27W7R1_ok,cut27W7R2_ok,cut27W7R3_ok,cut27W7R4_ok,cut27W7R5_ok,cut27W7R6_ok,cut27W7R7_ok,cut27W7R8_ok,cut27W7R9_ok,cut27W7R10_ok,cut27W7R11_ok,cut27W7R12_ok,cut27W7R13_ok,cut27W7R14_ok,cut27W7R15_ok,cut27W7R16_ok,cut27W7R17_ok,cut27W7R18_ok,cut27W7R19_ok,cut27W7R20_ok,cut27W7R21_ok,cut27W7R22_ok,cut27W7R23_ok,cut27W7R24_ok,cut27W7R25_ok,cut27W7R26_ok,cut27W7R27_ok,cut27W7R28_ok,cut27W7R29_ok,cut27W7R30_ok,cut27W7R31_ok,cut27W7R32_ok,cut27W7R33_ok,cut27W7R34_ok,cut27W7R35_ok,cut27W7R36_ok,cut27W7R37_ok,cut27W7R38_ok]
  · decide
  · exact hb
  · exact windows circleLineWindow7 (by simp [circleLineWindows])

theorem cut27_root {s t : ℝ} (hb : eval (coordinateAssignment s t) cut27Base = 0)
    (windows : CircleLineHits s t) : HasRoot t [[-12,7]] := by
  have h0 := cut27W7_root hb windows
  exact h0

end E827.FiveAnchor
