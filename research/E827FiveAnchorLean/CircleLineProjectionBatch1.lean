module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor1 : Sparse := [([0,1],1),([0,0],-11)]

def circleLineBranch1_0 : SupportProjectionBranch := ⟨[([1,0],11),([0,0],-6)],⟨[(1,11),(0,-6)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_1 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-1)],⟨[(0,10)],[([0,0],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,-1)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_2 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],⟨[(2,800),(1,-420),(0,-270)],[([0,0],26),([0,1],1),([2,0],-4),([2,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_3 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-16)],⟨[(0,5)],[([0,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-16)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_4 : SupportProjectionBranch := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],⟨[(2,10275),(1,33525),(0,6950)],[([0,0],539),([0,1],49),([0,2],11),([0,3],1),([1,0],-7785),([1,1],-135),([2,0],3264),([2,1],-756),([2,2],-19),([2,3],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_5 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],⟨[(4,503200),(3,-2696100),(2,2707250),(1,-4927200),(0,1971850)],[([0,0],-119918),([0,1],2042),([0,2],598),([0,3],13),([1,0],296400),([1,1],-5400),([1,2],-1380),([1,3],-30),([2,0],-233350),([2,1],4510),([2,2],1910),([2,3],50),([3,0],384060),([3,1],19260),([3,2],-480),([3,3],-30),([4,0],-86432),([4,1],-7252),([4,2],592),([4,3],37)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_6 : SupportProjectionBranch := ⟨[([2,0],7),([1,0],-3),([0,0],1)],⟨[(2,7),(1,-3),(0,1)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_7 : SupportProjectionBranch := ⟨[([0,2],1),([0,1],20),([0,0],119)],⟨[(0,460)],[([0,0],-31),([0,1],-1)],[([0,0],1)],0⟩,⟨[(2,1),(1,20),(0,119)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_8 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],⟨[(2,10),(0,-20)],[([0,0],1),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_9 : SupportProjectionBranch := ⟨[([2,0],29),([1,0],-15),([0,0],8)],⟨[(2,29),(1,-15),(0,8)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_10 : SupportProjectionBranch := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],⟨[(0,337150)],[([0,0],11182),([0,1],-1498),([0,2],-592),([0,3],-37)],[([0,0],1)],0⟩,⟨[(4,37),(3,185),(2,-5014),(1,-27660),(0,460152)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_11 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],⟨[(2,20),(1,135),(0,-85)],[([0,0],11),([0,1],1),([2,0],-19),([2,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_12 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],⟨[(4,337150),(3,-1625700),(2,6176450),(1,-3628200),(0,1321300)],[([0,0],-123332),([0,1],-10792),([0,2],-598),([0,3],-13),([1,0],321000),([1,1],26400),([1,2],1380),([1,3],30),([2,0],-475750),([2,1],-34610),([2,2],-1910),([2,3],-50),([3,0],31740),([3,1],1740),([3,2],480),([3,3],30),([4,0],11182),([4,1],-1498),([4,2],-592),([4,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_13 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],⟨[(2,800),(1,-610),(0,260)],[([0,0],-4),([0,1],1),([1,0],8),([1,1],-2),([2,0],-4),([2,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_14 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],⟨[(2,29210),(1,-22700),(0,10010)],[([0,0],-100),([0,1],25),([1,0],280),([1,1],-70),([2,0],-196),([2,1],49)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_15 : SupportProjectionBranch := ⟨[([0,1],13),([0,0],162)],⟨[(0,305)],[([0,0],-13)],[([0,0],1)],0⟩,⟨[(1,13),(0,162)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_16 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],⟨[(1,10),(0,-60)],[([0,0],3),([1,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_17 : SupportProjectionBranch := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],⟨[(4,2537600),(3,-12563550),(2,38581375),(1,-26715600),(0,9944675)],[([0,0],-868009),([0,1],-58979),([0,2],-1891),([0,3],4),([1,0],2244600),([1,1],142740),([1,2],4050),([1,3],-15),([2,0],-3032885),([2,1],-195355),([2,2],-6755),([2,3],-10),([3,0],640530),([3,1],40410),([3,2],1440),([3,3],-15),([4,0],-41416),([4,1],-16676),([4,2],-3064),([4,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_18 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],⟨[(1,10),(0,-20)],[([0,0],1),([1,0],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_19 : SupportProjectionBranch := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],⟨[(3,25),(2,-15),(1,-5),(0,15)],[([0,0],-1),([1,0],1),([2,0],-1),([3,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_20 : SupportProjectionBranch := ⟨[([2,0],3),([1,0],1),([0,0],-3)],⟨[(2,3),(1,1),(0,-3)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_21 : SupportProjectionBranch := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],⟨[(2,503200),(1,314150),(0,-217100)],[([0,0],-21932),([0,1],248),([0,2],592),([0,3],37),([1,0],54614),([1,1],754),([1,2],-1184),([1,3],-74),([2,0],-86432),([2,1],-7252),([2,2],592),([2,3],37)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_22 : SupportProjectionBranch := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],⟨[(4,10275),(3,26450),(2,-22525),(1,23000),(0,-5200)],[([0,0],539),([0,1],49),([0,2],11),([0,3],1),([1,0],-3463),([1,1],-233),([1,2],-22),([1,3],-2),([2,0],7073),([2,1],163),([2,2],-8),([2,3],2),([3,0],-9913),([3,1],277),([3,2],38),([3,3],-2),([4,0],3264),([4,1],-756),([4,2],-19),([4,3],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_23 : SupportProjectionBranch := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],⟨[(3,85),(2,-275),(1,-305),(0,595)],[([0,0],-41),([0,1],-1),([1,0],31),([1,1],1),([2,0],-11),([2,1],-1),([3,0],1),([3,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_24 : SupportProjectionBranch := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],⟨[(1,140),(0,10)],[([0,0],-1),([1,0],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_25 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],⟨[(2,17900),(1,-29800),(0,10220)],[([0,0],-775),([0,1],-25),([1,0],2170),([1,1],70),([2,0],-1519),([2,1],-49)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_26 : SupportProjectionBranch := ⟨[([0,1],17),([0,0],-87)],⟨[(0,100)],[([0,0],-17)],[([0,0],1)],0⟩,⟨[(1,17),(0,-87)],[],[([0,0],1)],0⟩⟩
def circleLineBranch1_27 : SupportProjectionBranch := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],⟨[(2,119500),(1,335700),(0,157400)],[([0,0],-10399),([0,1],-209),([0,2],44),([0,3],4),([1,0],-46890),([1,1],-4770),([1,2],-180),([2,0],3781),([2,1],-1249),([2,2],-396),([2,3],-16)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_28 : SupportProjectionBranch := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],⟨[(2,100),(1,-150),(0,190)],[([0,0],-11),([1,0],12),([2,0],-17)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_29 : SupportProjectionBranch := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],⟨[(4,29210),(3,-36620),(2,2870),(1,18760),(0,-7860)],[([0,0],650),([0,1],25),([1,0],-1820),([1,1],-70),([2,0],1174),([2,1],74),([3,0],280),([3,1],-70),([4,0],-196),([4,1],49)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_30 : SupportProjectionBranch := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],⟨[(2,2537600),(1,-1011450),(0,-1872275)],[([0,0],190681),([0,1],16691),([0,2],1179),([0,3],44),([1,0],-33546),([1,1],4494),([1,2],1776),([1,3],111),([2,0],-41416),([2,1],-16676),([2,2],-3064),([2,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_31 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],⟨[(2,10),(1,-30),(0,-10)],[([0,0],-1),([1,0],6),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_32 : SupportProjectionBranch := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],⟨[(3,305),(2,-155),(1,-25),(0,115)],[([0,0],-7),([1,0],5),([2,0],-1),([3,0],-13)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_33 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],⟨[(1,350),(0,310)],[([0,0],-80),([0,1],-5),([1,0],32),([1,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_34 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],⟨[(3,420),(2,1205),(1,-990),(0,785)],[([0,0],-55),([0,1],-5),([1,0],-3),([1,1],7),([2,0],95),([2,1],-5),([3,0],-213),([3,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_35 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],⟨[(3,350),(2,-1370),(1,-2860),(0,3460)],[([0,0],-230),([0,1],-5),([1,0],242),([1,1],7),([2,0],-80),([2,1],-5),([3,0],32),([3,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_36 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],⟨[(1,434),(0,1748)],[([0,0],-118),([0,1],-5),([1,0],-112),([1,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_37 : SupportProjectionBranch := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],⟨[(2,98),(1,2373),(0,-1)],[([0,0],-139),([0,1],-20),([1,0],-39),([1,1],21),([2,0],32),([2,1],-35)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩
def circleLineBranch1_38 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],⟨[(3,434),(2,1412),(1,-880),(0,614)],[([0,0],-64),([0,1],-5),([1,0],50),([1,1],5),([2,0],-22),([2,1],-5),([3,0],-112),([3,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,-11)],[([0,0],1)],[],0⟩⟩

theorem circleLineBranch1_0_ok : circleLineBranch1_0.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_1_ok : circleLineBranch1_1.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_2_ok : circleLineBranch1_2.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_3_ok : circleLineBranch1_3.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_4_ok : circleLineBranch1_4.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_5_ok : circleLineBranch1_5.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_6_ok : circleLineBranch1_6.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_7_ok : circleLineBranch1_7.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_8_ok : circleLineBranch1_8.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_9_ok : circleLineBranch1_9.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_10_ok : circleLineBranch1_10.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_11_ok : circleLineBranch1_11.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_12_ok : circleLineBranch1_12.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_13_ok : circleLineBranch1_13.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_14_ok : circleLineBranch1_14.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_15_ok : circleLineBranch1_15.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_16_ok : circleLineBranch1_16.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_17_ok : circleLineBranch1_17.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_18_ok : circleLineBranch1_18.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_19_ok : circleLineBranch1_19.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_20_ok : circleLineBranch1_20.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_21_ok : circleLineBranch1_21.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_22_ok : circleLineBranch1_22.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_23_ok : circleLineBranch1_23.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_24_ok : circleLineBranch1_24.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_25_ok : circleLineBranch1_25.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_26_ok : circleLineBranch1_26.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_27_ok : circleLineBranch1_27.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_28_ok : circleLineBranch1_28.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_29_ok : circleLineBranch1_29.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_30_ok : circleLineBranch1_30.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_31_ok : circleLineBranch1_31.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_32_ok : circleLineBranch1_32.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_33_ok : circleLineBranch1_33.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_34_ok : circleLineBranch1_34.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_35_ok : circleLineBranch1_35.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_36_ok : circleLineBranch1_36.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_37_ok : circleLineBranch1_37.check circleLineFactor1 = true := by decide
theorem circleLineBranch1_38_ok : circleLineBranch1_38.check circleLineFactor1 = true := by decide

def circleLineFiber1 : SupportProjectionFiber := ⟨circleLineFactor1,1,[
  circleLineBranch1_0,
  circleLineBranch1_1,
  circleLineBranch1_2,
  circleLineBranch1_3,
  circleLineBranch1_4,
  circleLineBranch1_5,
  circleLineBranch1_6,
  circleLineBranch1_7,
  circleLineBranch1_8,
  circleLineBranch1_9,
  circleLineBranch1_10,
  circleLineBranch1_11,
  circleLineBranch1_12,
  circleLineBranch1_13,
  circleLineBranch1_14,
  circleLineBranch1_15,
  circleLineBranch1_16,
  circleLineBranch1_17,
  circleLineBranch1_18,
  circleLineBranch1_19,
  circleLineBranch1_20,
  circleLineBranch1_21,
  circleLineBranch1_22,
  circleLineBranch1_23,
  circleLineBranch1_24,
  circleLineBranch1_25,
  circleLineBranch1_26,
  circleLineBranch1_27,
  circleLineBranch1_28,
  circleLineBranch1_29,
  circleLineBranch1_30,
  circleLineBranch1_31,
  circleLineBranch1_32,
  circleLineBranch1_33,
  circleLineBranch1_34,
  circleLineBranch1_35,
  circleLineBranch1_36,
  circleLineBranch1_37,
  circleLineBranch1_38]⟩

theorem circleLineFiber1_checked : circleLineFiber1.branches.all (SupportProjectionBranch.check circleLineFiber1.factor) = true := by
  simp only [circleLineFiber1,List.all_cons,List.all_nil,Bool.true_and,circleLineBranch1_0_ok, circleLineBranch1_1_ok, circleLineBranch1_2_ok, circleLineBranch1_3_ok, circleLineBranch1_4_ok, circleLineBranch1_5_ok, circleLineBranch1_6_ok, circleLineBranch1_7_ok, circleLineBranch1_8_ok, circleLineBranch1_9_ok, circleLineBranch1_10_ok, circleLineBranch1_11_ok, circleLineBranch1_12_ok, circleLineBranch1_13_ok, circleLineBranch1_14_ok, circleLineBranch1_15_ok, circleLineBranch1_16_ok, circleLineBranch1_17_ok, circleLineBranch1_18_ok, circleLineBranch1_19_ok, circleLineBranch1_20_ok, circleLineBranch1_21_ok, circleLineBranch1_22_ok, circleLineBranch1_23_ok, circleLineBranch1_24_ok, circleLineBranch1_25_ok, circleLineBranch1_26_ok, circleLineBranch1_27_ok, circleLineBranch1_28_ok, circleLineBranch1_29_ok, circleLineBranch1_30_ok, circleLineBranch1_31_ok, circleLineBranch1_32_ok, circleLineBranch1_33_ok, circleLineBranch1_34_ok, circleLineBranch1_35_ok, circleLineBranch1_36_ok, circleLineBranch1_37_ok, circleLineBranch1_38_ok]

end E827.FiveAnchor
