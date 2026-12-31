module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor27 : Sparse := [([0,1],7),([0,0],-12)]

def circleLineBranch27_0 : SupportProjectionBranch := ⟨[([1,0],11),([0,0],-6)],⟨[(1,11),(0,-6)],[],[([0,0],1)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_1 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-1)],⟨[(0,5)],[([0,0],-1)],[([0,0],7)],0⟩,⟨[(1,1),(0,-1)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_2 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],⟨[(2,38160),(1,-20580),(0,-620)],[([0,0],117),([0,1],7),([2,0],-93),([2,1],7)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_3 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-16)],⟨[(0,100)],[([0,0],1)],[([0,0],-7)],0⟩,⟨[(1,1),(0,-16)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_4 : SupportProjectionBranch := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],⟨[(2,67414275),(1,-98232750),(0,31409775)],[([0,0],-40608),([0,1],-23688),([0,2],588),([0,3],343),([1,0],-2240280),([1,1],-46305),([2,0],3621792),([2,1],-204253),([2,2],-9702),([2,3],343)],[([0,0],-2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_5 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],⟨[(4,953046000),(3,-2790579600),(2,-1600700400),(1,5522144400),(0,-2179526400)],[([0,0],51022404),([0,1],1275204),([0,2],-163709),([0,3],-4459),([1,0],-126679800),([1,1],-2706900),([1,2],377790),([1,3],10290),([2,0],105300000),([2,1],4809420),([2,2],-495880),([2,3],-17150),([3,0],-73291080),([3,1],-8298780),([3,2],69090),([3,3],10290),([4,0],10127196),([4,1],4574976),([4,2],-85211),([4,3],-12691)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_6 : SupportProjectionBranch := ⟨[([2,0],7),([1,0],-3),([0,0],1)],⟨[(2,7),(1,-3),(0,1)],[],[([0,0],1)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_7 : SupportProjectionBranch := ⟨[([0,2],1),([0,1],20),([0,0],119)],⟨[(0,7655)],[([0,0],-152),([0,1],-7)],[([0,0],49)],0⟩,⟨[(2,1),(1,20),(0,119)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_8 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],⟨[(2,135),(0,-75)],[([0,0],1),([2,0],1)],[([0,0],-7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_9 : SupportProjectionBranch := ⟨[([2,0],29),([1,0],-15),([0,0],8)],⟨[(2,29),(1,-15),(0,8)],[],[([0,0],1)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_10 : SupportProjectionBranch := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],⟨[(0,958602600)],[([0,0],12185196),([0,1],1573726),([0,2],-85211),([0,3],-12691)],[([0,0],2401)],0⟩,⟨[(4,37),(3,185),(2,-5014),(1,-27660),(0,460152)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_11 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],⟨[(2,6885),(1,-6615),(0,-1620)],[([0,0],-12),([0,1],-7),([2,0],198),([2,1],-7)],[([0,0],49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_12 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],⟨[(4,958602600),(3,-3094340400),(2,2769256800),(1,-451818000),(0,-30357000)],[([0,0],-4543596),([0,1],-1726046),([0,2],-163709),([0,3],-4459),([1,0],18203400),([1,1],4496100),([1,2],377790),([1,3],10290),([2,0],-42052800),([2,1],-5514880),([2,2],-495880),([2,3],-17150),([3,0],2443320),([3,1],-1095780),([3,2],69090),([3,3],10290),([4,0],12185196),([4,1],1573726),([4,2],-85211),([4,3],-12691)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_13 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],⟨[(2,38160),(1,-27810),(0,11700)],[([0,0],-93),([0,1],7),([1,0],186),([1,1],-14),([2,0],-93),([2,1],7)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_14 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],⟨[(2,1380330),(1,-1039500),(0,464490)],[([0,0],-2325),([0,1],175),([1,0],6510),([1,1],-490),([2,0],-4557),([2,1],343)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_15 : SupportProjectionBranch := ⟨[([0,1],13),([0,0],162)],⟨[(0,1290)],[([0,0],-13)],[([0,0],7)],0⟩,⟨[(1,13),(0,162)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_16 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],⟨[(1,135),(0,-225)],[([0,0],3),([1,0],1)],[([0,0],-7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_17 : SupportProjectionBranch := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],⟨[(4,4319616600),(3,-14247333000),(2,17105531400),(1,-8381604600),(0,2147277600)],[([0,0],-99591552),([0,1],-14228802),([0,2],-661353),([0,3],1372),([1,0],293298300),([1,1],36142470),([1,2],1436925),([1,3],-5145),([2,0],-381097980),([2,1],-45437490),([2,2],-2285115),([2,3],-3430),([3,0],83273940),([3,1],9356130),([3,2],541695),([3,3],-5145),([4,0],56610252),([4,1],4606812),([4,2],-719712),([4,3],-35672)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_18 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],⟨[(1,5),(0,-75)],[([0,0],1),([1,0],-1)],[([0,0],7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_19 : SupportProjectionBranch := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],⟨[(3,240),(2,-170),(1,30),(0,40)],[([0,0],-1),([1,0],1),([2,0],-1),([3,0],1)],[([0,0],-7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_20 : SupportProjectionBranch := ⟨[([2,0],3),([1,0],1),([0,0],-3)],⟨[(2,3),(1,1),(0,-3)],[],[([0,0],1)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_21 : SupportProjectionBranch := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],⟨[(2,953046000),(1,-1914823800),(0,957808800)],[([0,0],11891196),([0,1],2002476),([0,2],-85211),([0,3],-12691),([1,0],-23488392),([1,1],-4433702),([1,2],170422),([1,3],25382),([2,0],10127196),([2,1],4574976),([2,2],-85211),([2,3],-12691)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_22 : SupportProjectionBranch := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],⟨[(4,67414275),(3,-144651825),(2,109540350),(1,-32555925),(0,2237625)],[([0,0],-40608),([0,1],-23688),([0,2],588),([0,3],343),([1,0],-306864),([1,1],1071),([1,2],-1176),([1,3],-686),([2,0],1931844),([2,1],70469),([2,2],-9114),([2,3],686),([3,0],-4471164),([3,1],-15099),([3,2],19404),([3,3],-686),([4,0],3621792),([4,1],-204253),([4,2],-9702),([4,3],343)],[([0,0],-2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_23 : SupportProjectionBranch := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],⟨[(3,5400),(2,-19260),(1,-60),(0,9720)],[([0,0],-222),([0,1],-7),([1,0],152),([1,1],7),([2,0],-12),([2,1],-7),([3,0],-58),([3,1],7)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_24 : SupportProjectionBranch := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],⟨[(1,525),(0,5)],[([0,0],-1),([1,0],-7)],[([0,0],7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_25 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],⟨[(2,147735),(1,-418250),(0,128655)],[([0,0],-3800),([0,1],-175),([1,0],10640),([1,1],490),([2,0],-7448),([2,1],-343)],[([0,0],49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_26 : SupportProjectionBranch := ⟨[([0,1],17),([0,0],-87)],⟨[(0,405)],[([0,0],17)],[([0,0],-7)],0⟩,⟨[(1,17),(0,-87)],[],[([0,0],1)],0⟩⟩
def circleLineBranch27_27 : SupportProjectionBranch := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],⟨[(2,295737075),(1,-433499850),(0,141415875)],[([0,0],-3178872),([0,1],-233667),([0,2],2352),([0,3],1372),([1,0],91980),([1,1],-1062810),([1,2],-61740),([2,0],7586868),([2,1],920213),([2,2],-84868),([2,3],-5488)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_28 : SupportProjectionBranch := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],⟨[(2,405),(1,270),(0,-615)],[([0,0],11),([1,0],-12),([2,0],17)],[([0,0],-7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_29 : SupportProjectionBranch := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],⟨[(4,1380330),(3,-1721580),(2,732520),(1,36540),(0,-69890)],[([0,0],2925),([0,1],175),([1,0],-8190),([1,1],-490),([2,0],3408),([2,1],518),([3,0],6510),([3,1],-490),([4,0],-4557),([4,1],343)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_30 : SupportProjectionBranch := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],⟨[(2,4319616600),(1,-2875807800),(0,476020800)],[([0,0],5393568),([0,1],1729658),([0,2],264257),([0,3],15092),([1,0],-36555588),([1,1],-4721178),([1,2],255633),([1,3],38073),([2,0],56610252),([2,1],4606812),([2,2],-719712),([2,3],-35672)],[([0,0],2401)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_31 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],⟨[(2,135),(1,180),(0,-135)],[([0,0],-1),([1,0],6),([2,0],1)],[([0,0],-7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_32 : SupportProjectionBranch := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],⟨[(3,1290),(2,-1150),(1,150),(0,350)],[([0,0],-7),([1,0],5),([2,0],-1),([3,0],-13)],[([0,0],7)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_33 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],⟨[(1,37170),(0,-25110)],[([0,0],-235),([0,1],-35),([1,0],-231),([1,1],49)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_34 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],⟨[(3,70875),(2,-98370),(1,44415),(0,-9540)],[([0,0],60),([0,1],35),([1,0],476),([1,1],-49),([2,0],-990),([2,1],35),([3,0],1946),([3,1],-49)],[([0,0],49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_35 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],⟨[(3,37170),(2,-107430),(1,-24570),(0,60990)],[([0,0],-1285),([0,1],-35),([1,0],1239),([1,1],49),([2,0],-235),([2,1],-35),([3,0],-231),([3,1],49)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_36 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],⟨[(1,35154),(0,-28062)],[([0,0],501),([0,1],35),([1,0],329),([1,1],49)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_37 : SupportProjectionBranch := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],⟨[(2,7938),(1,-114912),(0,78894)],[([0,0],-327),([0,1],140),([1,0],1638),([1,1],-147),([2,0],-2499),([2,1],245)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩
def circleLineBranch27_38 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],⟨[(3,35154),(2,-55278),(1,16470),(0,2934)],[([0,0],123),([0,1],35),([1,0],-25),([1,1],-35),([2,0],-171),([2,1],35),([3,0],329),([3,1],49)],[([0,0],-49)],0⟩,⟨[(1,7),(0,-12)],[([0,0],1)],[],0⟩⟩

theorem circleLineBranch27_0_ok : circleLineBranch27_0.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_1_ok : circleLineBranch27_1.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_2_ok : circleLineBranch27_2.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_3_ok : circleLineBranch27_3.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_4_ok : circleLineBranch27_4.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_5_ok : circleLineBranch27_5.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_6_ok : circleLineBranch27_6.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_7_ok : circleLineBranch27_7.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_8_ok : circleLineBranch27_8.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_9_ok : circleLineBranch27_9.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_10_ok : circleLineBranch27_10.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_11_ok : circleLineBranch27_11.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_12_ok : circleLineBranch27_12.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_13_ok : circleLineBranch27_13.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_14_ok : circleLineBranch27_14.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_15_ok : circleLineBranch27_15.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_16_ok : circleLineBranch27_16.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_17_ok : circleLineBranch27_17.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_18_ok : circleLineBranch27_18.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_19_ok : circleLineBranch27_19.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_20_ok : circleLineBranch27_20.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_21_ok : circleLineBranch27_21.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_22_ok : circleLineBranch27_22.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_23_ok : circleLineBranch27_23.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_24_ok : circleLineBranch27_24.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_25_ok : circleLineBranch27_25.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_26_ok : circleLineBranch27_26.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_27_ok : circleLineBranch27_27.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_28_ok : circleLineBranch27_28.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_29_ok : circleLineBranch27_29.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_30_ok : circleLineBranch27_30.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_31_ok : circleLineBranch27_31.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_32_ok : circleLineBranch27_32.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_33_ok : circleLineBranch27_33.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_34_ok : circleLineBranch27_34.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_35_ok : circleLineBranch27_35.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_36_ok : circleLineBranch27_36.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_37_ok : circleLineBranch27_37.check circleLineFactor27 = true := by decide
theorem circleLineBranch27_38_ok : circleLineBranch27_38.check circleLineFactor27 = true := by decide

def circleLineFiber27 : SupportProjectionFiber := ⟨circleLineFactor27,1,[
  circleLineBranch27_0,
  circleLineBranch27_1,
  circleLineBranch27_2,
  circleLineBranch27_3,
  circleLineBranch27_4,
  circleLineBranch27_5,
  circleLineBranch27_6,
  circleLineBranch27_7,
  circleLineBranch27_8,
  circleLineBranch27_9,
  circleLineBranch27_10,
  circleLineBranch27_11,
  circleLineBranch27_12,
  circleLineBranch27_13,
  circleLineBranch27_14,
  circleLineBranch27_15,
  circleLineBranch27_16,
  circleLineBranch27_17,
  circleLineBranch27_18,
  circleLineBranch27_19,
  circleLineBranch27_20,
  circleLineBranch27_21,
  circleLineBranch27_22,
  circleLineBranch27_23,
  circleLineBranch27_24,
  circleLineBranch27_25,
  circleLineBranch27_26,
  circleLineBranch27_27,
  circleLineBranch27_28,
  circleLineBranch27_29,
  circleLineBranch27_30,
  circleLineBranch27_31,
  circleLineBranch27_32,
  circleLineBranch27_33,
  circleLineBranch27_34,
  circleLineBranch27_35,
  circleLineBranch27_36,
  circleLineBranch27_37,
  circleLineBranch27_38]⟩

theorem circleLineFiber27_checked : circleLineFiber27.branches.all (SupportProjectionBranch.check circleLineFiber27.factor) = true := by
  simp only [circleLineFiber27,List.all_cons,List.all_nil,Bool.true_and,circleLineBranch27_0_ok, circleLineBranch27_1_ok, circleLineBranch27_2_ok, circleLineBranch27_3_ok, circleLineBranch27_4_ok, circleLineBranch27_5_ok, circleLineBranch27_6_ok, circleLineBranch27_7_ok, circleLineBranch27_8_ok, circleLineBranch27_9_ok, circleLineBranch27_10_ok, circleLineBranch27_11_ok, circleLineBranch27_12_ok, circleLineBranch27_13_ok, circleLineBranch27_14_ok, circleLineBranch27_15_ok, circleLineBranch27_16_ok, circleLineBranch27_17_ok, circleLineBranch27_18_ok, circleLineBranch27_19_ok, circleLineBranch27_20_ok, circleLineBranch27_21_ok, circleLineBranch27_22_ok, circleLineBranch27_23_ok, circleLineBranch27_24_ok, circleLineBranch27_25_ok, circleLineBranch27_26_ok, circleLineBranch27_27_ok, circleLineBranch27_28_ok, circleLineBranch27_29_ok, circleLineBranch27_30_ok, circleLineBranch27_31_ok, circleLineBranch27_32_ok, circleLineBranch27_33_ok, circleLineBranch27_34_ok, circleLineBranch27_35_ok, circleLineBranch27_36_ok, circleLineBranch27_37_ok, circleLineBranch27_38_ok]

end E827.FiveAnchor
