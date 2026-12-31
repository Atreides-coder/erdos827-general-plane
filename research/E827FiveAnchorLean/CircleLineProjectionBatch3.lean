module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor3 : Sparse := [([0,1],1),([0,0],4)]

def circleLineBranch3_0 : SupportProjectionBranch := ⟨[([1,0],11),([0,0],-6)],⟨[(1,11),(0,-6)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_1 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-1)],⟨[(0,5)],[([0,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-1)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_2 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],⟨[(2,680),(1,-420),(0,60)],[([0,0],11),([0,1],1),([2,0],-19),([2,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_3 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-16)],⟨[(0,20)],[([0,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-16)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_4 : SupportProjectionBranch := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],⟨[(2,99075),(1,-75150),(0,13775)],[([0,0],224),([0,1],-56),([0,2],-4),([0,3],1),([1,0],-5760),([1,1],-135),([2,0],13224),([2,1],-411),([2,2],-34),([2,3],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_5 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],⟨[(4,251600),(3,-1822800),(2,653200),(1,459600),(0,-181600)],[([0,0],117788),([0,1],6148),([0,2],-403),([0,3],-13),([1,0],-301800),([1,1],-13500),([1,2],930),([1,3],30),([2,0],198400),([2,1],21140),([2,2],-1160),([2,3],-50),([3,0],-73560),([3,1],-24660),([3,2],30),([3,3],30),([4,0],-48988),([4,1],13912),([4,2],-37),([4,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_6 : SupportProjectionBranch := ⟨[([2,0],7),([1,0],-3),([0,0],1)],⟨[(2,7),(1,-3),(0,1)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_7 : SupportProjectionBranch := ⟨[([0,2],1),([0,1],20),([0,0],119)],⟨[(0,55)],[([0,0],-16),([0,1],-1)],[([0,0],1)],0⟩,⟨[(2,1),(1,20),(0,119)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_8 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],⟨[(2,25),(0,-5)],[([0,0],1),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_9 : SupportProjectionBranch := ⟨[([2,0],29),([1,0],-15),([0,0],8)],⟨[(2,29),(1,-15),(0,8)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_10 : SupportProjectionBranch := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],⟨[(0,488200)],[([0,0],7012),([0,1],5162),([0,2],-37),([0,3],-37)],[([0,0],1)],0⟩,⟨[(4,37),(3,185),(2,-5014),(1,-27660),(0,460152)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_11 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],⟨[(2,325),(1,-135),(0,-20)],[([0,0],4),([0,1],-1),([2,0],34),([2,1],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_12 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],⟨[(4,488200),(3,-1167600),(2,706400),(1,-94800),(0,-12200)],[([0,0],5788),([0,1],-2602),([0,2],-403),([0,3],-13),([1,0],600),([1,1],7500),([1,2],930),([1,3],30),([2,0],-59200),([2,1],-8960),([2,2],-1160),([2,3],-50),([3,0],27240),([3,1],-3660),([3,2],30),([3,3],30),([4,0],7012),([4,1],5162),([4,2],-37),([4,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_13 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],⟨[(2,680),(1,-370),(0,140)],[([0,0],-19),([0,1],1),([1,0],38),([1,1],-2),([2,0],-19),([2,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_14 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],⟨[(2,23330),(1,-14300),(0,7010)],[([0,0],-475),([0,1],25),([1,0],1330),([1,1],-70),([2,0],-931),([2,1],49)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_15 : SupportProjectionBranch := ⟨[([0,1],13),([0,0],162)],⟨[(0,110)],[([0,0],-13)],[([0,0],1)],0⟩,⟨[(1,13),(0,162)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_16 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],⟨[(1,25),(0,-15)],[([0,0],3),([1,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_17 : SupportProjectionBranch := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],⟨[(4,2281400),(3,-5020200),(2,3197800),(1,-624600),(0,5600)],[([0,0],-97744),([0,1],-30374),([0,2],-1951),([0,3],4),([1,0],350100),([1,1],81090),([1,2],4275),([1,3],-15),([2,0],-505460),([2,1],-94630),([2,2],-6605),([2,3],-10),([3,0],124380),([3,1],17910),([3,2],1665),([3,3],-15),([4,0],49844),([4,1],23044),([4,2],-1504),([4,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_18 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],⟨[(1,5),(0,5)],[([0,0],-1),([1,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_19 : SupportProjectionBranch := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],⟨[(3,40),(2,-30),(1,10)],[([0,0],-1),([1,0],1),([2,0],-1),([3,0],1)],[([0,0],-1)],1⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_20 : SupportProjectionBranch := ⟨[([2,0],3),([1,0],1),([0,0],-3)],⟨[(2,3),(1,1),(0,-3)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_21 : SupportProjectionBranch := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],⟨[(2,251600),(1,-875000),(0,454400)],[([0,0],-988),([0,1],6412),([0,2],-37),([0,3],-37),([1,0],9976),([1,1],-14074),([1,2],74),([1,3],74),([2,0],-48988),([2,1],13912),([2,2],-37),([2,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_22 : SupportProjectionBranch := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],⟨[(4,99075),(3,-127825),(2,69950),(1,-18325),(0,1625)],[([0,0],224),([0,1],-56),([0,2],-4),([0,3],1),([1,0],-808),([1,1],-23),([1,2],8),([1,3],-2),([2,0],3668),([2,1],403),([2,2],-38),([2,3],2),([3,0],-11308),([3,1],-413),([3,2],68),([3,3],-2),([4,0],13224),([4,1],-411),([4,2],-34),([4,3],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_23 : SupportProjectionBranch := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],⟨[(3,40),(2,-380),(1,100),(0,40)],[([0,0],-26),([0,1],-1),([1,0],16),([1,1],1),([2,0],4),([2,1],-1),([3,0],-14),([3,1],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_24 : SupportProjectionBranch := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],⟨[(1,35),(0,-5)],[([0,0],-1),([1,0],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_25 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],⟨[(2,1945),(1,1450),(0,-95)],[([0,0],400),([0,1],25),([1,0],-1120),([1,1],-70),([2,0],784),([2,1],49)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_26 : SupportProjectionBranch := ⟨[([0,1],17),([0,0],-87)],⟨[(0,155)],[([0,0],17)],[([0,0],-1)],0⟩,⟨[(1,17),(0,-87)],[],[([0,0],1)],0⟩⟩
def circleLineBranch3_27 : SupportProjectionBranch := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],⟨[(2,171475),(1,-124650),(0,20675)],[([0,0],-5584),([0,1],-629),([0,2],-16),([0,3],4),([1,0],13860),([1,1],-2070),([1,2],-180),([2,0],2596),([2,1],3731),([2,2],-156),([2,3],-16)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_28 : SupportProjectionBranch := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],⟨[(2,155),(1,-30),(0,-25)],[([0,0],11),([1,0],-12),([2,0],17)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_29 : SupportProjectionBranch := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],⟨[(4,23330),(3,-28220),(2,16040),(1,-4340),(0,390)],[([0,0],275),([0,1],25),([1,0],-770),([1,1],-70),([2,0],64),([2,1],74),([3,0],1330),([3,1],-70),([4,0],-931),([4,1],49)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_30 : SupportProjectionBranch := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],⟨[(2,2281400),(1,-1464600),(0,227200)],[([0,0],496),([0,1],1646),([0,2],519),([0,3],44),([1,0],-21036),([1,1],-15486),([1,2],111),([1,3],111),([2,0],49844),([2,1],23044),([2,2],-1504),([2,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_31 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],⟨[(2,25),(1,60),(0,-25)],[([0,0],-1),([1,0],6),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_32 : SupportProjectionBranch := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],⟨[(3,110),(2,-170),(1,50),(0,10)],[([0,0],-7),([1,0],5),([2,0],-1),([3,0],-13)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_33 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],⟨[(1,410),(0,-590)],[([0,0],-5),([0,1],-5),([1,0],-73),([1,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_34 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],⟨[(3,3195),(2,-2930),(1,1455),(0,-260)],[([0,0],-20),([0,1],5),([1,0],108),([1,1],-7),([2,0],-170),([2,1],5),([3,0],318),([3,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_35 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],⟨[(3,410),(2,-2270),(1,350),(0,310)],[([0,0],-155),([0,1],-5),([1,0],137),([1,1],7),([2,0],-5),([2,1],-5),([3,0],-73),([3,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_36 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],⟨[(1,826),(0,-278)],[([0,0],43),([0,1],5),([1,0],7),([1,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_37 : SupportProjectionBranch := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],⟨[(2,2678),(1,528),(0,-886)],[([0,0],161),([0,1],-20),([1,0],-354),([1,1],21),([2,0],557),([2,1],-35)],[([0,0],1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩
def circleLineBranch3_38 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],⟨[(3,826),(2,-1382),(1,430),(0,46)],[([0,0],-11),([0,1],5),([1,0],25),([1,1],-5),([2,0],-53),([2,1],5),([3,0],7),([3,1],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,4)],[([0,0],1)],[],0⟩⟩

theorem circleLineBranch3_0_ok : circleLineBranch3_0.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_1_ok : circleLineBranch3_1.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_2_ok : circleLineBranch3_2.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_3_ok : circleLineBranch3_3.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_4_ok : circleLineBranch3_4.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_5_ok : circleLineBranch3_5.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_6_ok : circleLineBranch3_6.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_7_ok : circleLineBranch3_7.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_8_ok : circleLineBranch3_8.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_9_ok : circleLineBranch3_9.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_10_ok : circleLineBranch3_10.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_11_ok : circleLineBranch3_11.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_12_ok : circleLineBranch3_12.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_13_ok : circleLineBranch3_13.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_14_ok : circleLineBranch3_14.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_15_ok : circleLineBranch3_15.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_16_ok : circleLineBranch3_16.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_17_ok : circleLineBranch3_17.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_18_ok : circleLineBranch3_18.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_19_ok : circleLineBranch3_19.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_20_ok : circleLineBranch3_20.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_21_ok : circleLineBranch3_21.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_22_ok : circleLineBranch3_22.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_23_ok : circleLineBranch3_23.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_24_ok : circleLineBranch3_24.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_25_ok : circleLineBranch3_25.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_26_ok : circleLineBranch3_26.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_27_ok : circleLineBranch3_27.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_28_ok : circleLineBranch3_28.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_29_ok : circleLineBranch3_29.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_30_ok : circleLineBranch3_30.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_31_ok : circleLineBranch3_31.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_32_ok : circleLineBranch3_32.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_33_ok : circleLineBranch3_33.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_34_ok : circleLineBranch3_34.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_35_ok : circleLineBranch3_35.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_36_ok : circleLineBranch3_36.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_37_ok : circleLineBranch3_37.check circleLineFactor3 = true := by decide
theorem circleLineBranch3_38_ok : circleLineBranch3_38.check circleLineFactor3 = true := by decide

def circleLineFiber3 : SupportProjectionFiber := ⟨circleLineFactor3,1,[
  circleLineBranch3_0,
  circleLineBranch3_1,
  circleLineBranch3_2,
  circleLineBranch3_3,
  circleLineBranch3_4,
  circleLineBranch3_5,
  circleLineBranch3_6,
  circleLineBranch3_7,
  circleLineBranch3_8,
  circleLineBranch3_9,
  circleLineBranch3_10,
  circleLineBranch3_11,
  circleLineBranch3_12,
  circleLineBranch3_13,
  circleLineBranch3_14,
  circleLineBranch3_15,
  circleLineBranch3_16,
  circleLineBranch3_17,
  circleLineBranch3_18,
  circleLineBranch3_19,
  circleLineBranch3_20,
  circleLineBranch3_21,
  circleLineBranch3_22,
  circleLineBranch3_23,
  circleLineBranch3_24,
  circleLineBranch3_25,
  circleLineBranch3_26,
  circleLineBranch3_27,
  circleLineBranch3_28,
  circleLineBranch3_29,
  circleLineBranch3_30,
  circleLineBranch3_31,
  circleLineBranch3_32,
  circleLineBranch3_33,
  circleLineBranch3_34,
  circleLineBranch3_35,
  circleLineBranch3_36,
  circleLineBranch3_37,
  circleLineBranch3_38]⟩

theorem circleLineFiber3_checked : circleLineFiber3.branches.all (SupportProjectionBranch.check circleLineFiber3.factor) = true := by
  simp only [circleLineFiber3,List.all_cons,List.all_nil,Bool.true_and,circleLineBranch3_0_ok, circleLineBranch3_1_ok, circleLineBranch3_2_ok, circleLineBranch3_3_ok, circleLineBranch3_4_ok, circleLineBranch3_5_ok, circleLineBranch3_6_ok, circleLineBranch3_7_ok, circleLineBranch3_8_ok, circleLineBranch3_9_ok, circleLineBranch3_10_ok, circleLineBranch3_11_ok, circleLineBranch3_12_ok, circleLineBranch3_13_ok, circleLineBranch3_14_ok, circleLineBranch3_15_ok, circleLineBranch3_16_ok, circleLineBranch3_17_ok, circleLineBranch3_18_ok, circleLineBranch3_19_ok, circleLineBranch3_20_ok, circleLineBranch3_21_ok, circleLineBranch3_22_ok, circleLineBranch3_23_ok, circleLineBranch3_24_ok, circleLineBranch3_25_ok, circleLineBranch3_26_ok, circleLineBranch3_27_ok, circleLineBranch3_28_ok, circleLineBranch3_29_ok, circleLineBranch3_30_ok, circleLineBranch3_31_ok, circleLineBranch3_32_ok, circleLineBranch3_33_ok, circleLineBranch3_34_ok, circleLineBranch3_35_ok, circleLineBranch3_36_ok, circleLineBranch3_37_ok, circleLineBranch3_38_ok]

end E827.FiveAnchor
