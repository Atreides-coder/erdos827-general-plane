module

public import E827FiveAnchorLean.RootIsolation

@[expose] public section

namespace E827.FiveAnchor.Certificate.Dense

set_option maxHeartbeats 0
set_option maxRecDepth 8192

def rootBatch6 : List (Coeffs × Cover) := [
  ([3131458603,1882124532,-529295422,-50952588,11749995],⟨256,-2048,[⟨-1570,false⟩,⟨-1567,true⟩,⟨-329,false⟩,⟨-326,true⟩,⟨1337,false⟩,⟨1340,true⟩,⟨1665,false⟩,⟨1668,true⟩,⟨2048,false⟩]⟩),
  ([-205757440,62790531,123106321,65498,-3668586,-457133,82953],⟨256,-768,[⟨-419,false⟩,⟨-416,true⟩,⟨275,false⟩,⟨278,true⟩,⟨1598,false⟩,⟨1601,true⟩,⟨2055,false⟩,⟨2058,true⟩,⟨2560,false⟩]⟩),
  ([-102440999,573635133,-51899740,3168044440,-1072883760,-1471595392,121165824],⟨256,-768,[⟨-455,false⟩,⟨-452,true⟩,⟨39,false⟩,⟨42,true⟩,⟨321,false⟩,⟨324,true⟩,⟨3245,false⟩,⟨3248,true⟩,⟨3584,false⟩]⟩),
  ([-84833135,500192979,-102569320,2541795850,-1066034340,-1062256000,82036992],⟨256,-768,[⟨-511,false⟩,⟨-508,true⟩,⟨39,false⟩,⟨42,true⟩,⟨312,false⟩,⟨315,true⟩,⟨3514,false⟩,⟨3517,true⟩,⟨3840,false⟩]⟩),
  ([-21275822,1213415,147968610,267375440,210955300,69618249,8370600],⟨256,-1024,[⟨-609,false⟩,⟨-194,false⟩,⟨-191,true⟩,⟨73,false⟩,⟨76,true⟩,⟨512,false⟩]⟩),
  ([-3126323,-1891749,2607298,-4230664,2604672,-704320,59136],⟨256,-512,[⟨-150,false⟩,⟨-147,true⟩,⟨332,false⟩,⟨812,false⟩,⟨1772,false⟩,⟨1775,true⟩,⟨2048,false⟩]⟩),
  ([-3045693,25735374,41319048,39345626,11476517,1576520,336000],⟨256,-1024,[⟨-746,false⟩,⟨-743,true⟩,⟨24,false⟩,⟨27,true⟩,⟨512,false⟩]⟩),
  ([-2500791,-12948074,13715505,-5538170,-59674590,-3441968,653568],⟨256,-2304,[⟨-1844,false⟩,⟨-1841,true⟩,⟨-190,false⟩,⟨-187,true⟩,⟨-44,false⟩,⟨-41,true⟩,⟨366,false⟩,⟨773,false⟩,⟨1588,false⟩,⟨3217,false⟩,⟨3220,true⟩,⟨3584,false⟩]⟩)]

theorem rootBatch6_checked : rootBatch6.all (fun row => row.2.check row.1) = true := by
  decide

end E827.FiveAnchor.Certificate.Dense
