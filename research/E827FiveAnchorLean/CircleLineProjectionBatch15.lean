module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor15 : Sparse := [([0,1],1),([0,0],54)]

def circleLineBranch15_0 : SupportProjectionBranch := ⟨[([1,0],11),([0,0],-6)],⟨[(1,11),(0,-6)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_1 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-1)],⟨[(0,55)],[([0,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-1)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_2 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],⟨[(2,2970),(1,420),(0,2090)],[([0,0],39),([0,1],-1),([2,0],69),([2,1],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_3 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-16)],⟨[(0,70)],[([0,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,-16)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_4 : SupportProjectionBranch := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],⟨[(2,10960425),(1,-1350),(0,8280225)],[([0,0],153576),([0,1],-2844),([0,2],54),([0,3],-1),([1,0],-990),([1,1],135),([2,0],203826),([2,1],-3989),([2,2],84),([2,3],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_5 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],⟨[(4,246153600),(3,-170740800),(2,178027200),(1,-78782400),(0,32702400)],[([0,0],617688),([0,1],-8802),([0,2],247),([0,3],-13),([1,0],-1489800),([1,1],21000),([1,2],-570),([1,3],30),([2,0],3299400),([2,1],-55860),([2,2],1340),([2,3],-50),([3,0],-3133560),([3,1],54840),([3,2],-1470),([3,3],30),([4,0],4550112),([4,1],-84138),([4,2],1813),([4,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_6 : SupportProjectionBranch := ⟨[([2,0],7),([1,0],-3),([0,0],1)],⟨[(2,7),(1,-3),(0,1)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_7 : SupportProjectionBranch := ⟨[([0,2],1),([0,1],20),([0,0],119)],⟨[(0,1955)],[([0,0],34),([0,1],-1)],[([0,0],1)],0⟩,⟨[(2,1),(1,20),(0,119)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_8 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],⟨[(2,75),(0,45)],[([0,0],1),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_9 : SupportProjectionBranch := ⟨[([2,0],29),([1,0],-15),([0,0],8)],⟨[(2,29),(1,-15),(0,8)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_10 : SupportProjectionBranch := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],⟨[(0,272815200)],[([0,0],5043612),([0,1],-92888),([0,2],1813),([0,3],-37)],[([0,0],1)],0⟩,⟨[(4,37),(3,185),(2,-5014),(1,-27660),(0,460152)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_11 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],⟨[(2,4725),(1,-135),(0,2880)],[([0,0],54),([0,1],-1),([2,0],84),([2,1],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_12 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],⟨[(4,272815200),(3,-221745600),(2,246470400),(1,-120916800),(0,50896800)],[([0,0],943188),([0,1],-17552),([0,2],247),([0,3],-13),([1,0],-2237400),([1,1],42000),([1,2],-570),([1,3],30),([2,0],4546800),([2,1],-85960),([2,2],1340),([2,3],-50),([3,0],-4082760),([3,1],75840),([3,2],-1470),([3,3],30),([4,0],5043612),([4,1],-92888),([4,2],1813),([4,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_13 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],⟨[(2,2970),(1,-6930),(0,3510)],[([0,0],69),([0,1],-1),([1,0],-138),([1,1],2),([2,0],69),([2,1],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_14 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],⟨[(2,155520),(1,-241200),(0,84240)],[([0,0],1725),([0,1],-25),([1,0],-4830),([1,1],70),([2,0],3381),([2,1],-49)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_15 : SupportProjectionBranch := ⟨[([0,1],13),([0,0],162)],⟨[(0,540)],[([0,0],13)],[([0,0],-1)],0⟩,⟨[(1,13),(0,162)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_16 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],⟨[(1,75),(0,135)],[([0,0],3),([1,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_17 : SupportProjectionBranch := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],⟨[(4,542084400),(3,313696800),(2,-650851200),(1,539330400),(0,-238820400)],[([0,0],-4429944),([0,1],77976),([0,2],-2151),([0,3],4),([1,0],10025100),([1,1],-173160),([1,2],5025),([1,3],-15),([2,0],-12149460),([2,1],208620),([2,2],-6105),([2,3],-10),([3,0],5911380),([3,1],-105840),([3,2],2415),([3,3],-15),([4,0],10000044),([4,1],-182556),([4,2],3696),([4,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_18 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],⟨[(1,55),(0,-45)],[([0,0],-1),([1,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_19 : SupportProjectionBranch := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],⟨[(3,90),(2,-80),(1,60),(0,-50)],[([0,0],-1),([1,0],1),([2,0],-1),([3,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_20 : SupportProjectionBranch := ⟨[([2,0],3),([1,0],1),([0,0],-3)],⟨[(2,3),(1,1),(0,-3)],[],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_21 : SupportProjectionBranch := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],⟨[(2,246153600),(1,-534204000),(0,269006400)],[([0,0],4973112),([0,1],-91638),([0,2],1813),([0,3],-37),([1,0],-9875724),([1,1],182026),([1,2],-3626),([1,3],74),([2,0],4550112),([2,1],-84138),([2,2],1813),([2,3],-37)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_22 : SupportProjectionBranch := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],⟨[(4,10960425),(3,-26082675),(2,22121550),(1,-16916175),(0,8292375)],[([0,0],153576),([0,1],-2844),([0,2],54),([0,3],-1),([1,0],-313542),([1,1],5823),([1,2],-108),([1,3],2),([2,0],410682),([2,1],-7703),([2,2],138),([2,3],-2),([3,0],-484542),([3,1],9213),([3,2],-168),([3,3],2),([4,0],203826),([4,1],-3989),([4,2],84),([4,3],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_23 : SupportProjectionBranch := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],⟨[(3,3360),(2,-2520),(1,1800),(0,-1440)],[([0,0],-24),([0,1],1),([1,0],34),([1,1],-1),([2,0],-54),([2,1],1),([3,0],64),([3,1],-1)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_24 : SupportProjectionBranch := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],⟨[(1,315),(0,55)],[([0,0],1),([1,0],7)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_25 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],⟨[(2,91155),(1,-134450),(0,47595)],[([0,0],850),([0,1],-25),([1,0],-2380),([1,1],70),([2,0],1666),([2,1],-49)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_26 : SupportProjectionBranch := ⟨[([0,1],17),([0,0],-87)],⟨[(0,1005)],[([0,0],17)],[([0,0],-1)],0⟩,⟨[(1,17),(0,-87)],[],[([0,0],1)],0⟩⟩
def circleLineBranch15_27 : SupportProjectionBranch := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],⟨[(2,93453975),(1,-20086650),(0,-32385825)],[([0,0],-600534),([0,1],10971),([0,2],-216),([0,3],4),([1,0],-368640),([1,1],6930),([1,2],-180),([2,0],1727646),([2,1],-31669),([2,2],644),([2,3],-16)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_28 : SupportProjectionBranch := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],⟨[(2,1005),(1,-630),(0,525)],[([0,0],11),([1,0],-12),([2,0],17)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_29 : SupportProjectionBranch := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],⟨[(4,155520),(3,-227280),(2,180560),(1,-146160),(0,53360)],[([0,0],975),([0,1],-25),([1,0],-2730),([1,1],70),([2,0],3636),([2,1],-74),([3,0],-4830),([3,1],70),([4,0],3381),([4,1],-49)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_30 : SupportProjectionBranch := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],⟨[(2,542084400),(1,-818445600),(0,-274942800)],[([0,0],-5095704),([0,1],94496),([0,2],-1681),([0,3],44),([1,0],-15130836),([1,1],278664),([1,2],-5439),([1,3],111),([2,0],10000044),([2,1],-182556),([2,2],3696),([2,3],-104)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_31 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],⟨[(2,75),(1,360),(0,-75)],[([0,0],-1),([1,0],6),([2,0],1)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_32 : SupportProjectionBranch := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],⟨[(3,540),(2,220),(1,-300),(0,340)],[([0,0],7),([1,0],-5),([2,0],1),([3,0],13)],[([0,0],-1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_33 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],⟨[(1,22140),(0,-12660)],[([0,0],-245),([0,1],5),([1,0],423),([1,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_34 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],⟨[(3,37995),(2,-24930),(1,25755),(0,-14760)],[([0,0],-270),([0,1],5),([1,0],458),([1,1],-7),([2,0],-420),([2,1],5),([3,0],668),([3,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_35 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],⟨[(3,22140),(2,-10980),(1,11700),(0,-6060)],[([0,0],-95),([0,1],5),([1,0],213),([1,1],-7),([2,0],-245),([2,1],5),([3,0],423),([3,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_36 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],⟨[(1,17724),(0,11628)],[([0,0],207),([0,1],-5),([1,0],343),([1,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_37 : SupportProjectionBranch := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],⟨[(2,125028),(1,-73872),(0,61164)],[([0,0],1161),([0,1],-20),([1,0],-1404),([1,1],21),([2,0],2307),([2,1],-35)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩
def circleLineBranch15_38 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],⟨[(3,17724),(2,17532),(1,-15180),(0,14004)],[([0,0],261),([0,1],-5),([1,0],-275),([1,1],5),([2,0],303),([2,1],-5),([3,0],343),([3,1],-7)],[([0,0],1)],0⟩,⟨[(1,1),(0,54)],[([0,0],1)],[],0⟩⟩

theorem circleLineBranch15_0_ok : circleLineBranch15_0.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_1_ok : circleLineBranch15_1.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_2_ok : circleLineBranch15_2.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_3_ok : circleLineBranch15_3.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_4_ok : circleLineBranch15_4.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_5_ok : circleLineBranch15_5.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_6_ok : circleLineBranch15_6.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_7_ok : circleLineBranch15_7.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_8_ok : circleLineBranch15_8.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_9_ok : circleLineBranch15_9.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_10_ok : circleLineBranch15_10.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_11_ok : circleLineBranch15_11.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_12_ok : circleLineBranch15_12.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_13_ok : circleLineBranch15_13.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_14_ok : circleLineBranch15_14.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_15_ok : circleLineBranch15_15.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_16_ok : circleLineBranch15_16.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_17_ok : circleLineBranch15_17.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_18_ok : circleLineBranch15_18.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_19_ok : circleLineBranch15_19.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_20_ok : circleLineBranch15_20.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_21_ok : circleLineBranch15_21.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_22_ok : circleLineBranch15_22.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_23_ok : circleLineBranch15_23.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_24_ok : circleLineBranch15_24.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_25_ok : circleLineBranch15_25.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_26_ok : circleLineBranch15_26.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_27_ok : circleLineBranch15_27.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_28_ok : circleLineBranch15_28.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_29_ok : circleLineBranch15_29.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_30_ok : circleLineBranch15_30.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_31_ok : circleLineBranch15_31.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_32_ok : circleLineBranch15_32.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_33_ok : circleLineBranch15_33.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_34_ok : circleLineBranch15_34.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_35_ok : circleLineBranch15_35.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_36_ok : circleLineBranch15_36.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_37_ok : circleLineBranch15_37.check circleLineFactor15 = true := by decide
theorem circleLineBranch15_38_ok : circleLineBranch15_38.check circleLineFactor15 = true := by decide

def circleLineFiber15 : SupportProjectionFiber := ⟨circleLineFactor15,1,[
  circleLineBranch15_0,
  circleLineBranch15_1,
  circleLineBranch15_2,
  circleLineBranch15_3,
  circleLineBranch15_4,
  circleLineBranch15_5,
  circleLineBranch15_6,
  circleLineBranch15_7,
  circleLineBranch15_8,
  circleLineBranch15_9,
  circleLineBranch15_10,
  circleLineBranch15_11,
  circleLineBranch15_12,
  circleLineBranch15_13,
  circleLineBranch15_14,
  circleLineBranch15_15,
  circleLineBranch15_16,
  circleLineBranch15_17,
  circleLineBranch15_18,
  circleLineBranch15_19,
  circleLineBranch15_20,
  circleLineBranch15_21,
  circleLineBranch15_22,
  circleLineBranch15_23,
  circleLineBranch15_24,
  circleLineBranch15_25,
  circleLineBranch15_26,
  circleLineBranch15_27,
  circleLineBranch15_28,
  circleLineBranch15_29,
  circleLineBranch15_30,
  circleLineBranch15_31,
  circleLineBranch15_32,
  circleLineBranch15_33,
  circleLineBranch15_34,
  circleLineBranch15_35,
  circleLineBranch15_36,
  circleLineBranch15_37,
  circleLineBranch15_38]⟩

theorem circleLineFiber15_checked : circleLineFiber15.branches.all (SupportProjectionBranch.check circleLineFiber15.factor) = true := by
  simp only [circleLineFiber15,List.all_cons,List.all_nil,Bool.true_and,circleLineBranch15_0_ok, circleLineBranch15_1_ok, circleLineBranch15_2_ok, circleLineBranch15_3_ok, circleLineBranch15_4_ok, circleLineBranch15_5_ok, circleLineBranch15_6_ok, circleLineBranch15_7_ok, circleLineBranch15_8_ok, circleLineBranch15_9_ok, circleLineBranch15_10_ok, circleLineBranch15_11_ok, circleLineBranch15_12_ok, circleLineBranch15_13_ok, circleLineBranch15_14_ok, circleLineBranch15_15_ok, circleLineBranch15_16_ok, circleLineBranch15_17_ok, circleLineBranch15_18_ok, circleLineBranch15_19_ok, circleLineBranch15_20_ok, circleLineBranch15_21_ok, circleLineBranch15_22_ok, circleLineBranch15_23_ok, circleLineBranch15_24_ok, circleLineBranch15_25_ok, circleLineBranch15_26_ok, circleLineBranch15_27_ok, circleLineBranch15_28_ok, circleLineBranch15_29_ok, circleLineBranch15_30_ok, circleLineBranch15_31_ok, circleLineBranch15_32_ok, circleLineBranch15_33_ok, circleLineBranch15_34_ok, circleLineBranch15_35_ok, circleLineBranch15_36_ok, circleLineBranch15_37_ok, circleLineBranch15_38_ok]

end E827.FiveAnchor
