module

public import E827FiveAnchorLean.SupportProjectionCover

@[expose] public section

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineFactor0 : Sparse := [([1,0],6),([0,0],7)]

def circleLineBranch0_0 : SupportProjectionBranch := ⟨[([1,0],11),([0,0],-6)],⟨[(1,11),(0,-6)],[],[([0,0],1)],0⟩,⟨[(0,113)],[([0,0],11)],[([0,0],-6)],0⟩⟩
def circleLineBranch0_1 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-1)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,1),(0,-1)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_2 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,0],420),([0,2],1),([0,1],15),([0,0],-16)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,85),(1,-195),(0,-55260)],[([0,0],-7812),([0,1],-105),([0,2],7),([1,0],4536),([1,1],90),([1,2],-6)],[([0,0],36)],0⟩⟩
def circleLineBranch0_3 : SupportProjectionBranch := ⟨[([0,1],1),([0,0],-16)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,1),(0,-16)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_4 : SupportProjectionBranch := ⟨[([2,4],1),([2,3],-30),([2,2],-547),([2,1],11580),([2,0],-46179),([1,2],-135),([1,1],-6300),([1,0],52110),([0,4],1),([0,2],-72),([0,0],-12879)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,85),(3,-1470),(2,-23725),(1,832020),(0,-4915035)],[([0,0],-635913),([0,1],118860),([0,2],-3019),([0,3],-210),([0,4],7),([1,0],277074),([1,1],-69480),([1,2],3282),([1,3],180),([1,4],-6)],[([0,0],36)],0⟩⟩
def circleLineBranch0_5 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-13764),([4,1],-6660),([4,0],447552),([3,4],-30),([3,3],-150),([3,2],24540),([3,1],172200),([3,0],-1528560),([2,4],50),([2,3],1360),([2,2],-16500),([2,1],-282960),([2,0],-140400),([1,4],-30),([1,3],-1050),([1,2],9780),([1,1],355800),([1,0],1666800),([0,4],13),([0,3],455),([0,2],-4536),([0,1],-142380),([0,0],-652752)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,300985),(3,5329205),(2,-133322700),(1,-1592013780),(0,606515040)],[([0,0],207497376),([0,1],-201069900),([0,2],-18206292),([0,3],677075),([0,4],40591),([1,0],-486451008),([1,1],106471800),([1,2],13794696),([1,3],-385950),([1,4],-29238),([2,0],442952064),([2,1],-38873520),([2,2],-8769168),([2,3],79020),([2,4],15804),([3,0],-96671232),([3,1],1438560),([3,2],2973024),([3,3],-39960),([3,4],-7992)],[([0,0],1296)],0⟩⟩
def circleLineBranch0_6 : SupportProjectionBranch := ⟨[([2,0],7),([1,0],-3),([0,0],1)],⟨[(2,7),(1,-3),(0,1)],[],[([0,0],1)],0⟩,⟨[(0,505)],[([0,0],67),([1,0],-42)],[([0,0],36)],0⟩⟩
def circleLineBranch0_7 : SupportProjectionBranch := ⟨[([0,2],1),([0,1],20),([0,0],119)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,1),(1,20),(0,119)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_8 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([0,1],1),([0,0],9)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,85),(0,-705)],[([0,0],-147),([0,1],7),([1,0],126),([1,1],-6)],[([0,0],36)],0⟩⟩
def circleLineBranch0_9 : SupportProjectionBranch := ⟨[([2,0],29),([1,0],-15),([0,0],8)],⟨[(2,29),(1,-15),(0,8)],[],[([0,0],1)],0⟩,⟨[(0,2339)],[([0,0],293),([1,0],-174)],[([0,0],36)],0⟩⟩
def circleLineBranch0_10 : SupportProjectionBranch := ⟨[([0,4],37),([0,3],185),([0,2],-5014),([0,1],-27660),([0,0],460152)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,37),(3,185),(2,-5014),(1,-27660),(0,460152)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_11 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-30),([2,0],189),([1,0],-135),([0,2],1),([0,0],-36)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,85),(1,-1470),(0,13635)],[([0,0],2133),([0,1],-210),([0,2],7),([1,0],-1134),([1,1],180),([1,2],-6)],[([0,0],36)],0⟩⟩
def circleLineBranch0_12 : SupportProjectionBranch := ⟨[([4,4],37),([4,3],185),([4,2],-5014),([4,1],-27660),([4,0],460152),([3,4],-30),([3,3],-150),([3,2],3540),([3,1],-12600),([3,0],-1276560),([2,4],50),([2,3],1360),([2,2],13600),([2,1],95040),([2,0],943200),([1,4],-30),([1,3],-1050),([1,2],-11220),([1,1],-30600),([1,0],-97200),([0,4],13),([0,3],455),([0,2],4214),([0,1],4620),([0,0],-35352)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,300985),(3,5329205),(2,27092450),(1,179424420),(0,5496940440)],[([0,0],791822376),([0,1],24776700),([0,2],3090158),([0,3],677075),([0,4],40591),([1,0],-660709008),([1,1],-15571800),([1,2],-571404),([1,3],-385950),([1,4],-29238),([2,0],391695264),([2,1],-4248720),([2,2],-2028168),([2,3],79020),([2,4],15804),([3,0],-99392832),([3,1],5974560),([3,2],1083024),([3,3],-39960),([3,4],-7992)],[([0,0],1296)],0⟩⟩
def circleLineBranch0_13 : SupportProjectionBranch := ⟨[([2,2],1),([2,1],-15),([2,0],-756),([1,2],-2),([1,1],30),([1,0],522),([0,2],1),([0,1],-15),([0,0],-216)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,169),(1,-2535),(0,-66744)],[([0,0],-8424),([0,1],-285),([0,2],19),([1,0],4536),([1,1],90),([1,2],-6)],[([0,0],36)],0⟩⟩
def circleLineBranch0_14 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],-735),([2,0],-27054),([1,2],-70),([1,1],1050),([1,0],19620),([0,2],25),([0,1],-375),([0,0],-8910)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,6241),(1,-93615),(0,-2470446)],[([0,0],-307098),([0,1],-11445),([0,2],763),([1,0],162324),([1,1],4410),([1,2],-294)],[([0,0],36)],0⟩⟩
def circleLineBranch0_15 : SupportProjectionBranch := ⟨[([0,1],13),([0,0],162)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,13),(0,162)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_16 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-21),([0,1],3),([0,0],27)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,11),(0,309)],[([0,0],21),([0,1],-1)],[([0,0],6)],0⟩⟩
def circleLineBranch0_17 : SupportProjectionBranch := ⟨[([4,4],104),([4,3],1920),([4,2],-17028),([4,1],-142020),([4,0],2082024),([3,4],15),([3,3],-1605),([3,2],-24570),([3,1],-196020),([3,0],-5517720),([2,4],10),([2,3],6645),([2,2],121050),([2,1],883980),([2,0],5219640),([1,4],15),([1,3],-4215),([1,2],-98190),([1,1],-674460),([1,0],-2025000),([0,4],-4),([0,3],1935),([0,2],38178),([0,1],219240),([0,0],396576)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,104305),(3,14257815),(2,210577500),(1,1462839210),(0,14568807420)],[([0,0],2044546596),([0,1],188681670),([0,2],26548308),([0,3],1857705),([0,4],15271),([1,0],-1565011368),([1,1],-99291420),([1,2],-13666104),([1,3],-1202130),([1,4],-14478),([2,0],858248784),([2,1],3275640),([2,2],508032),([2,3],415260),([2,4],11484),([3,0],-224858592),([3,1],15338160),([3,2],1839024),([3,3],-207360),([3,4],-11232)],[([0,0],648)],0⟩⟩
def circleLineBranch0_18 : SupportProjectionBranch := ⟨[([1,1],1),([1,0],-1),([0,1],-1),([0,0],-9)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,13),(0,47)],[([0,0],-1),([0,1],1)],[([0,0],-6)],0⟩⟩
def circleLineBranch0_19 : SupportProjectionBranch := ⟨[([3,1],1),([3,0],-36),([2,1],-1),([2,0],26),([1,1],1),([1,0],-6),([0,1],-1),([0,0],-4)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,1105),(0,-20640)],[([0,0],-3072),([0,1],127),([1,0],2448),([1,1],-78),([2,0],-1296),([2,1],36)],[([0,0],-216)],0⟩⟩
def circleLineBranch0_20 : SupportProjectionBranch := ⟨[([2,0],3),([1,0],1),([0,0],-3)],⟨[(2,3),(1,1),(0,-3)],[],[([0,0],1)],0⟩,⟨[(0,1)],[([0,0],-5),([1,0],6)],[([0,0],-12)],0⟩⟩
def circleLineBranch0_21 : SupportProjectionBranch := ⟨[([2,4],37),([2,3],185),([2,2],-13764),([2,1],-6660),([2,0],447552),([1,4],-74),([1,3],-370),([1,2],13778),([1,1],46320),([1,0],-914904),([0,4],37),([0,3],185),([0,2],-6264),([0,1],-24660),([0,0],458352)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,6253),(3,31265),(2,-1478616),(1,-3159540),(0,76856688)],[([0,0],8622288),([0,1],-324540),([0,2],-179016),([0,3],3515),([0,4],703),([1,0],-2685312),([1,1],39960),([1,2],82584),([1,3],-1110),([1,4],-222)],[([0,0],36)],0⟩⟩
def circleLineBranch0_22 : SupportProjectionBranch := ⟨[([4,4],1),([4,3],-30),([4,2],-547),([4,1],11580),([4,0],-46179),([3,4],-2),([3,3],60),([3,2],-141),([3,1],-12960),([3,0],82593),([2,4],2),([2,3],-30),([2,2],251),([2,1],5280),([2,0],-55278),([1,4],-2),([1,2],9),([1,1],-900),([1,0],15093),([0,4],1),([0,2],-72),([0,0],-729)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,14365),(3,-248430),(2,-687325),(1,65149980),(0,-402127965)],[([0,0],-57311883),([0,1],9307140),([0,2],-84859),([0,3],-35490),([0,4],1867),([1,0],46330110),([1,1],-7810920),([1,2],71070),([1,3],30420),([1,4],-1230),([2,0],-29477196),([2,1],5717520),([2,2],-107388),([2,3],-20520),([2,4],684),([3,0],9974664),([3,1],-2501280),([3,2],118152),([3,3],6480),([3,4],-216)],[([0,0],1296)],0⟩⟩
def circleLineBranch0_23 : SupportProjectionBranch := ⟨[([3,2],1),([3,1],-10),([3,0],-96),([2,2],-1),([2,0],396),([1,2],1),([1,1],20),([1,0],-36),([0,2],-1),([0,1],-30),([0,0],-144)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,1105),(1,8090),(0,-127320)],[([0,0],-22632),([0,1],230),([0,2],127),([1,0],18288),([1,1],420),([1,2],-78),([2,0],-3456),([2,1],-360),([2,2],36)],[([0,0],-216)],0⟩⟩
def circleLineBranch0_24 : SupportProjectionBranch := ⟨[([1,1],7),([1,0],63),([0,1],1),([0,0],-1)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,43),(0,447)],[([0,0],63),([0,1],7)],[([0,0],-6)],0⟩⟩
def circleLineBranch0_25 : SupportProjectionBranch := ⟨[([2,2],49),([2,1],980),([2,0],1191),([1,2],-70),([1,1],-1400),([1,0],-5930),([0,2],25),([0,1],500),([0,0],1695)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,6241),(1,124820),(0,368439)],[([0,0],43917),([0,1],15260),([0,2],763),([1,0],-7146),([1,1],-5880),([1,2],-294)],[([0,0],36)],0⟩⟩
def circleLineBranch0_26 : SupportProjectionBranch := ⟨[([0,1],17),([0,0],-87)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,17),(0,-87)],[],[([0,0],1)],0⟩⟩
def circleLineBranch0_27 : SupportProjectionBranch := ⟨[([2,4],16),([2,3],220),([2,2],-3107),([2,1],-17520),([2,0],161091),([1,3],180),([1,2],2790),([1,1],-5580),([1,0],-180090),([0,4],-4),([0,2],693),([0,1],8100),([0,0],43011)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,640),(3,3220),(2,-244475),(1,-332520),(0,17005635)],[([0,0],2208177),([0,1],-89160),([0,2],-38489),([0,3],460),([0,4],112),([1,0],-966546),([1,1],105120),([1,2],18642),([1,3],-1320),([1,4],-96)],[([0,0],36)],0⟩⟩
def circleLineBranch0_28 : SupportProjectionBranch := ⟨[([2,1],17),([2,0],-87),([1,1],-12),([1,0],-18),([0,1],11),([0,0],69)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,1733),(0,-1023)],[([0,0],-501),([0,1],191),([1,0],522),([1,1],-102)],[([0,0],36)],0⟩⟩
def circleLineBranch0_29 : SupportProjectionBranch := ⟨[([4,2],49),([4,1],-735),([4,0],-27054),([3,2],-70),([3,1],1050),([3,0],33540),([2,2],74),([2,1],360),([2,0],-15784),([1,2],-70),([1,1],-1050),([1,0],1260),([0,2],25),([0,1],375),([0,0],710)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,530485),(1,-1216995),(0,-162809910)],[([0,0],-23390010),([0,1],-243285),([0,2],71155),([1,0],19815300),([1,1],402930),([1,2],-48030),([2,0],-14062248),([2,1],-412020),([2,2],27468),([3,0],5843664),([3,1],158760),([3,2],-10584)],[([0,0],1296)],0⟩⟩
def circleLineBranch0_30 : SupportProjectionBranch := ⟨[([2,4],104),([2,3],1920),([2,2],-17028),([2,1],-142020),([2,0],2082024),([1,4],-111),([1,3],-555),([1,2],15042),([1,1],82980),([1,0],-1380456),([0,4],-44),([0,3],-695),([0,2],-3722),([0,1],-7080),([0,0],225216)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(4,4087),(3,46185),(2,-800064),(1,-5349510),(0,84053052)],[([0,0],11428452),([0,1],-746010),([0,2],-104724),([0,3],8385),([0,4],697),([1,0],-6246072),([1,1],426060),([1,2],51084),([1,3],-5760),([1,4],-312)],[([0,0],18)],0⟩⟩
def circleLineBranch0_31 : SupportProjectionBranch := ⟨[([2,1],1),([2,0],-21),([1,1],6),([1,0],-36),([0,1],-1),([0,0],21)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,239),(0,-1239)],[([0,0],-69),([0,1],29),([1,0],-126),([1,1],6)],[([0,0],-36)],0⟩⟩
def circleLineBranch0_32 : SupportProjectionBranch := ⟨[([3,1],13),([3,0],162),([2,1],1),([2,0],-166),([1,1],-5),([1,0],30),([0,1],7),([0,0],38)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(1,1393),(0,103722)],[([0,0],15990),([0,1],415),([1,0],-12780),([1,1],-510),([2,0],5832),([2,1],468)],[([0,0],-216)],0⟩⟩
def circleLineBranch0_33 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],-45),([1,0],-702),([0,2],-5),([0,1],-25),([0,0],570)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,79),(1,-165),(0,-8334)],[([0,0],-702),([0,1],-45),([0,2],7)],[([0,0],-6)],0⟩⟩
def circleLineBranch0_34 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-290),([3,0],1923),([2,2],-5),([2,1],150),([2,0],-2250),([1,2],7),([1,1],-80),([1,0],1023),([0,2],-5),([0,0],-180)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,6715),(1,-163730),(0,1617765)],[([0,0],225555),([0,1],-23390),([0,2],805),([1,0],-161766),([1,1],17580),([1,2],-474),([2,0],69228),([2,1],-10440),([2,2],252)],[([0,0],-216)],0⟩⟩
def circleLineBranch0_35 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],-45),([3,0],-702),([2,2],-5),([2,1],-25),([2,0],2250),([1,2],7),([1,1],165),([1,0],198),([0,2],-5),([0,1],-175),([0,0],-930)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,6715),(1,71295),(0,-651510)],[([0,0],-121770),([0,1],4785),([0,2],805),([1,0],110484),([1,1],990),([1,2],-474),([2,0],-25272),([2,1],-1620),([2,2],252)],[([0,0],-216)],0⟩⟩
def circleLineBranch0_36 : SupportProjectionBranch := ⟨[([1,2],7),([1,1],35),([1,0],-798),([0,2],5),([0,1],63),([0,0],450)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,19),(1,-133),(0,-8286)],[([0,0],-798),([0,1],35),([0,2],7)],[([0,0],-6)],0⟩⟩
def circleLineBranch0_37 : SupportProjectionBranch := ⟨[([2,2],35),([2,1],-417),([2,0],450),([1,2],-21),([1,1],270),([1,0],1944),([0,2],20),([0,1],-81),([0,0],-1530)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,3317),(1,-34689),(0,-114678)],[([0,0],-8514),([0,1],-4539),([0,2],371),([1,0],-2700),([1,1],2502),([1,2],-210)],[([0,0],36)],0⟩⟩
def circleLineBranch0_38 : SupportProjectionBranch := ⟨[([3,2],7),([3,1],35),([3,0],-798),([2,2],5),([2,1],-33),([2,0],1170),([1,2],-5),([1,1],5),([1,0],-330),([0,2],5),([0,1],9),([0,0],-90)],⟨[(1,6),(0,7)],[([0,0],1)],[],0⟩,⟨[(2,1409),(1,-21023),(0,681414)],[([0,0],100122),([0,1],-3281),([0,2],47),([1,0],-75636),([1,1],2658),([1,2],114),([2,0],28728),([2,1],-1260),([2,2],-252)],[([0,0],216)],0⟩⟩

theorem circleLineBranch0_0_ok : circleLineBranch0_0.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_1_ok : circleLineBranch0_1.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_2_ok : circleLineBranch0_2.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_3_ok : circleLineBranch0_3.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_4_ok : circleLineBranch0_4.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_5_ok : circleLineBranch0_5.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_6_ok : circleLineBranch0_6.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_7_ok : circleLineBranch0_7.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_8_ok : circleLineBranch0_8.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_9_ok : circleLineBranch0_9.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_10_ok : circleLineBranch0_10.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_11_ok : circleLineBranch0_11.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_12_ok : circleLineBranch0_12.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_13_ok : circleLineBranch0_13.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_14_ok : circleLineBranch0_14.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_15_ok : circleLineBranch0_15.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_16_ok : circleLineBranch0_16.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_17_ok : circleLineBranch0_17.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_18_ok : circleLineBranch0_18.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_19_ok : circleLineBranch0_19.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_20_ok : circleLineBranch0_20.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_21_ok : circleLineBranch0_21.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_22_ok : circleLineBranch0_22.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_23_ok : circleLineBranch0_23.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_24_ok : circleLineBranch0_24.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_25_ok : circleLineBranch0_25.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_26_ok : circleLineBranch0_26.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_27_ok : circleLineBranch0_27.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_28_ok : circleLineBranch0_28.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_29_ok : circleLineBranch0_29.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_30_ok : circleLineBranch0_30.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_31_ok : circleLineBranch0_31.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_32_ok : circleLineBranch0_32.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_33_ok : circleLineBranch0_33.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_34_ok : circleLineBranch0_34.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_35_ok : circleLineBranch0_35.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_36_ok : circleLineBranch0_36.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_37_ok : circleLineBranch0_37.check circleLineFactor0 = true := by decide
theorem circleLineBranch0_38_ok : circleLineBranch0_38.check circleLineFactor0 = true := by decide

def circleLineFiber0 : SupportProjectionFiber := ⟨circleLineFactor0,1,[
  circleLineBranch0_0,
  circleLineBranch0_1,
  circleLineBranch0_2,
  circleLineBranch0_3,
  circleLineBranch0_4,
  circleLineBranch0_5,
  circleLineBranch0_6,
  circleLineBranch0_7,
  circleLineBranch0_8,
  circleLineBranch0_9,
  circleLineBranch0_10,
  circleLineBranch0_11,
  circleLineBranch0_12,
  circleLineBranch0_13,
  circleLineBranch0_14,
  circleLineBranch0_15,
  circleLineBranch0_16,
  circleLineBranch0_17,
  circleLineBranch0_18,
  circleLineBranch0_19,
  circleLineBranch0_20,
  circleLineBranch0_21,
  circleLineBranch0_22,
  circleLineBranch0_23,
  circleLineBranch0_24,
  circleLineBranch0_25,
  circleLineBranch0_26,
  circleLineBranch0_27,
  circleLineBranch0_28,
  circleLineBranch0_29,
  circleLineBranch0_30,
  circleLineBranch0_31,
  circleLineBranch0_32,
  circleLineBranch0_33,
  circleLineBranch0_34,
  circleLineBranch0_35,
  circleLineBranch0_36,
  circleLineBranch0_37,
  circleLineBranch0_38]⟩

theorem circleLineFiber0_checked : circleLineFiber0.branches.all (SupportProjectionBranch.check circleLineFiber0.factor) = true := by
  simp only [circleLineFiber0,List.all_cons,List.all_nil,Bool.true_and,circleLineBranch0_0_ok, circleLineBranch0_1_ok, circleLineBranch0_2_ok, circleLineBranch0_3_ok, circleLineBranch0_4_ok, circleLineBranch0_5_ok, circleLineBranch0_6_ok, circleLineBranch0_7_ok, circleLineBranch0_8_ok, circleLineBranch0_9_ok, circleLineBranch0_10_ok, circleLineBranch0_11_ok, circleLineBranch0_12_ok, circleLineBranch0_13_ok, circleLineBranch0_14_ok, circleLineBranch0_15_ok, circleLineBranch0_16_ok, circleLineBranch0_17_ok, circleLineBranch0_18_ok, circleLineBranch0_19_ok, circleLineBranch0_20_ok, circleLineBranch0_21_ok, circleLineBranch0_22_ok, circleLineBranch0_23_ok, circleLineBranch0_24_ok, circleLineBranch0_25_ok, circleLineBranch0_26_ok, circleLineBranch0_27_ok, circleLineBranch0_28_ok, circleLineBranch0_29_ok, circleLineBranch0_30_ok, circleLineBranch0_31_ok, circleLineBranch0_32_ok, circleLineBranch0_33_ok, circleLineBranch0_34_ok, circleLineBranch0_35_ok, circleLineBranch0_36_ok, circleLineBranch0_37_ok, circleLineBranch0_38_ok]

end E827.FiveAnchor
