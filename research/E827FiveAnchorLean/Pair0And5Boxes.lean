module

public import E827FiveAnchorLean.PairBoxCoverage
public import E827FiveAnchorLean.RationalPair0And5

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry
namespace E827.FiveAnchor
open Certificate Certificate.Dense
set_option maxHeartbeats 0
set_option maxRecDepth 65536

def pair05Bands11 : SavedTwoBands :=
  ⟨11,[-149,-1569,34],⟨1048576,-2097152,[⟨-99375,false⟩,⟨-99372,true⟩,⟨48488071,false⟩,⟨48488074,true⟩,⟨50331648,false⟩]⟩,(-99375,-99372),(48488071,48488074)⟩
theorem pair05Bands11_valid : pair05Bands11.valid 0 5 (rational0And5Window2.candidates rational0And5Guards) (rational0And5Window2.candidates rational0And5Guards) = true := by decide +kernel
theorem pair05_match11 {s t : ℝ} (h : rational0And5Family.hits s t)
    (zs : value s [-149,-1569,34] = 0) (zt : value t [-149,-1569,34] = 0) : TwoRefMatch 0 5 s t :=
  SavedTwoBands.match_of_roots pair05Bands11_valid zs zt
    (h rational0And5Window2 (by simp [rational0And5Family,rational0And5Windows]))
    (h rational0And5Window2 (by simp [rational0And5Family,rational0And5Windows]))

def pair05Bands12 : SavedTwoBands :=
  ⟨12,[113,339,170],⟨1048576,-3145728,[⟨-1647325,false⟩,⟨-1647322,true⟩,⟨-443662,false⟩,⟨-443659,true⟩,⟨1048576,false⟩]⟩,(-1647325,-1647322),(-443662,-443659)⟩
theorem pair05Bands12_valid : pair05Bands12.valid 0 5 (rational0And5Window1.candidates rational0And5Guards) (rational0And5Window1.candidates rational0And5Guards) = true := by decide +kernel
theorem pair05_match12 {s t : ℝ} (h : rational0And5Family.hits s t)
    (zs : value s [113,339,170] = 0) (zt : value t [113,339,170] = 0) : TwoRefMatch 0 5 s t :=
  SavedTwoBands.match_of_roots pair05Bands12_valid zs zt
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))

def pair05Bands13 : SavedTwoBands :=
  ⟨13,[197,-1653,68],⟨1048576,-1048576,[⟨125584,false⟩,⟨125587,true⟩,⟨25364062,false⟩,⟨25364065,true⟩,⟨27262976,false⟩]⟩,(125584,125587),(25364062,25364065)⟩
theorem pair05Bands13_valid : pair05Bands13.valid 0 5 (rational0And5Window2.candidates rational0And5Guards) (rational0And5Window2.candidates rational0And5Guards) = true := by decide +kernel
theorem pair05_match13 {s t : ℝ} (h : rational0And5Family.hits s t)
    (zs : value s [197,-1653,68] = 0) (zt : value t [197,-1653,68] = 0) : TwoRefMatch 0 5 s t :=
  SavedTwoBands.match_of_roots pair05Bands13_valid zs zt
    (h rational0And5Window2 (by simp [rational0And5Family,rational0And5Windows]))
    (h rational0And5Window2 (by simp [rational0And5Family,rational0And5Windows]))

def pair05Bands15 : SavedTwoBands :=
  ⟨15,[1597,4791,1360],⟨1048576,-5242880,[⟨-3303030,false⟩,⟨-3303027,true⟩,⟨-390891,false⟩,⟨-390888,true⟩,⟨1048576,false⟩]⟩,(-3303030,-3303027),(-390891,-390888)⟩
theorem pair05Bands15_valid : pair05Bands15.valid 0 5 (rational0And5Window1.candidates rational0And5Guards) (rational0And5Window1.candidates rational0And5Guards) = true := by decide +kernel
theorem pair05_match15 {s t : ℝ} (h : rational0And5Family.hits s t)
    (zs : value s [1597,4791,1360] = 0) (zt : value t [1597,4791,1360] = 0) : TwoRefMatch 0 5 s t :=
  SavedTwoBands.match_of_roots pair05Bands15_valid zs zt
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))

def pair05Bands34 : SavedTwoBands :=
  ⟨34,[187,1021,-482,1282,204],⟨1048576,-8388608,[⟨-7069387,false⟩,⟨-7069384,true⟩,⟨-172857,false⟩,⟨-172854,true⟩,⟨1048576,false⟩]⟩,(-7069387,-7069384),(-172857,-172854)⟩
theorem pair05Bands34_valid : pair05Bands34.valid 0 5 (rational0And5Window1.candidates rational0And5Guards) (rational0And5Window1.candidates rational0And5Guards) = true := by decide +kernel
theorem pair05_match34 {s t : ℝ} (h : rational0And5Family.hits s t)
    (zs : value s [187,1021,-482,1282,204] = 0) (zt : value t [187,1021,-482,1282,204] = 0) : TwoRefMatch 0 5 s t :=
  SavedTwoBands.match_of_roots pair05Bands34_valid zs zt
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))
    (h rational0And5Window1 (by simp [rational0And5Family,rational0And5Windows]))

end E827.FiveAnchor
