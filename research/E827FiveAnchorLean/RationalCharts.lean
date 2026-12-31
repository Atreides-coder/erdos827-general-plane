module

public import E827FiveAnchorLean.RationalPairWindows

@[expose] public section

namespace E827.FiveAnchor
open Certificate
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def rationalChart0S : HPoly := ⟨[([2,0],270),([1,0],-135),([0,0],-675)],[([2,0],270),([1,0],945),([0,0],135)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart0S_eval (s t : ℝ) : rationalChart0S.eval (coordinateAssignment s t) = supportChart 0 s := by
  have data : (supportModel 0).rad = 0 ∧ (supportModel 0).xx = (1,0) ∧
      (supportModel 0).xy = (0,0) ∧ (supportModel 0).yy = (1,0) ∧
      (supportModel 0).lx = (9,0) ∧ (supportModel 0).ly = (-9,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart0S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart0T : HPoly := ⟨[([0,2],270),([0,1],-135),([0,0],-675)],[([0,2],270),([0,1],945),([0,0],135)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart0T_eval (s t : ℝ) : rationalChart0T.eval (coordinateAssignment s t) = supportChart 0 t := by
  have data : (supportModel 0).rad = 0 ∧ (supportModel 0).xx = (1,0) ∧
      (supportModel 0).xy = (0,0) ∧ (supportModel 0).yy = (1,0) ∧
      (supportModel 0).lx = (9,0) ∧ (supportModel 0).ly = (-9,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart0T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart3S : HPoly := ⟨[([2,0],270),([1,0],-585),([0,0],-1575)],[([2,0],270),([1,0],1845),([0,0],-315)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart3S_eval (s t : ℝ) : rationalChart3S.eval (coordinateAssignment s t) = supportChart 3 s := by
  have data : (supportModel 3).rad = 0 ∧ (supportModel 3).xx = (1,0) ∧
      (supportModel 3).xy = (0,0) ∧ (supportModel 3).yy = (1,0) ∧
      (supportModel 3).lx = (29,0) ∧ (supportModel 3).ly = (1,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart3S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart3T : HPoly := ⟨[([0,2],270),([0,1],-585),([0,0],-1575)],[([0,2],270),([0,1],1845),([0,0],-315)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart3T_eval (s t : ℝ) : rationalChart3T.eval (coordinateAssignment s t) = supportChart 3 t := by
  have data : (supportModel 3).rad = 0 ∧ (supportModel 3).xx = (1,0) ∧
      (supportModel 3).xy = (0,0) ∧ (supportModel 3).yy = (1,0) ∧
      (supportModel 3).lx = (29,0) ∧ (supportModel 3).ly = (1,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart3T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart4S : HPoly := ⟨[([2,0],270),([1,0],1125),([0,0],1845)],[([2,0],270),([1,0],-1575),([0,0],1395)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart4S_eval (s t : ℝ) : rationalChart4S.eval (coordinateAssignment s t) = supportChart 4 s := by
  have data : (supportModel 4).rad = 0 ∧ (supportModel 4).xx = (1,0) ∧
      (supportModel 4).xy = (0,0) ∧ (supportModel 4).yy = (1,0) ∧
      (supportModel 4).lx = (-47,0) ∧ (supportModel 4).ly = (-37,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart4S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart4T : HPoly := ⟨[([0,2],270),([0,1],1125),([0,0],1845)],[([0,2],270),([0,1],-1575),([0,0],1395)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart4T_eval (s t : ℝ) : rationalChart4T.eval (coordinateAssignment s t) = supportChart 4 t := by
  have data : (supportModel 4).rad = 0 ∧ (supportModel 4).xx = (1,0) ∧
      (supportModel 4).xy = (0,0) ∧ (supportModel 4).yy = (1,0) ∧
      (supportModel 4).lx = (-47,0) ∧ (supportModel 4).ly = (-37,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart4T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart5S : HPoly := ⟨[([2,0],1944),([1,0],-486),([0,0],-1458)],[([2,0],486),([1,0],3402)],[([2,0],162),([0,0],162)]⟩

theorem rationalChart5S_eval (s t : ℝ) : rationalChart5S.eval (coordinateAssignment s t) = supportChart 5 s := by
  have data : (supportModel 5).rad = 0 ∧ (supportModel 5).xx = (1,0) ∧
      (supportModel 5).xy = (0,0) ∧ (supportModel 5).yy = (1,0) ∧
      (supportModel 5).lx = (-3,0) ∧ (supportModel 5).ly = (-3,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart5S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart5T : HPoly := ⟨[([0,2],1944),([0,1],-486),([0,0],-1458)],[([0,2],486),([0,1],3402)],[([0,2],162),([0,0],162)]⟩

theorem rationalChart5T_eval (s t : ℝ) : rationalChart5T.eval (coordinateAssignment s t) = supportChart 5 t := by
  have data : (supportModel 5).rad = 0 ∧ (supportModel 5).xx = (1,0) ∧
      (supportModel 5).xy = (0,0) ∧ (supportModel 5).yy = (1,0) ∧
      (supportModel 5).lx = (-3,0) ∧ (supportModel 5).ly = (-3,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart5T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart10S : HPoly := ⟨[([2,0],540),([1,0],-675),([0,0],-135)],[([2,0],135),([1,0],675),([0,0],-540)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart10S_eval (s t : ℝ) : rationalChart10S.eval (coordinateAssignment s t) = supportChart 10 s := by
  have data : (supportModel 10).rad = 0 ∧ (supportModel 10).xx = (1,0) ∧
      (supportModel 10).xy = (0,0) ∧ (supportModel 10).yy = (1,0) ∧
      (supportModel 10).lx = (-9,0) ∧ (supportModel 10).ly = (9,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart10S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart10T : HPoly := ⟨[([0,2],540),([0,1],-675),([0,0],-135)],[([0,2],135),([0,1],675),([0,0],-540)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart10T_eval (s t : ℝ) : rationalChart10T.eval (coordinateAssignment s t) = supportChart 10 t := by
  have data : (supportModel 10).rad = 0 ∧ (supportModel 10).xx = (1,0) ∧
      (supportModel 10).xy = (0,0) ∧ (supportModel 10).yy = (1,0) ∧
      (supportModel 10).lx = (-9,0) ∧ (supportModel 10).ly = (9,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart10T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart11S : HPoly := ⟨[([2,0],540),([1,0],-855),([0,0],-225)],[([2,0],135),([1,0],765),([0,0],-720)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart11S_eval (s t : ℝ) : rationalChart11S.eval (coordinateAssignment s t) = supportChart 11 s := by
  have data : (supportModel 11).rad = 0 ∧ (supportModel 11).xx = (1,0) ∧
      (supportModel 11).xy = (0,0) ∧ (supportModel 11).yy = (1,0) ∧
      (supportModel 11).lx = (-7,0) ∧ (supportModel 11).ly = (13,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart11S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart11T : HPoly := ⟨[([0,2],540),([0,1],-855),([0,0],-225)],[([0,2],135),([0,1],765),([0,0],-720)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart11T_eval (s t : ℝ) : rationalChart11T.eval (coordinateAssignment s t) = supportChart 11 t := by
  have data : (supportModel 11).rad = 0 ∧ (supportModel 11).xx = (1,0) ∧
      (supportModel 11).xy = (0,0) ∧ (supportModel 11).yy = (1,0) ∧
      (supportModel 11).lx = (-7,0) ∧ (supportModel 11).ly = (13,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart11T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart12S : HPoly := ⟨[([2,0],540),([1,0],1125),([0,0],765)],[([2,0],135),([1,0],-225),([0,0],1260)],[([2,0],45),([0,0],45)]⟩

theorem rationalChart12S_eval (s t : ℝ) : rationalChart12S.eval (coordinateAssignment s t) = supportChart 12 s := by
  have data : (supportModel 12).rad = 0 ∧ (supportModel 12).xx = (1,0) ∧
      (supportModel 12).xy = (0,0) ∧ (supportModel 12).yy = (1,0) ∧
      (supportModel 12).lx = (-29,0) ∧ (supportModel 12).ly = (-31,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart12S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart12T : HPoly := ⟨[([0,2],540),([0,1],1125),([0,0],765)],[([0,2],135),([0,1],-225),([0,0],1260)],[([0,2],45),([0,0],45)]⟩

theorem rationalChart12T_eval (s t : ℝ) : rationalChart12T.eval (coordinateAssignment s t) = supportChart 12 t := by
  have data : (supportModel 12).rad = 0 ∧ (supportModel 12).xx = (1,0) ∧
      (supportModel 12).xy = (0,0) ∧ (supportModel 12).yy = (1,0) ∧
      (supportModel 12).lx = (-29,0) ∧ (supportModel 12).ly = (-31,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart12T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart15S : HPoly := ⟨[([2,0],-1944),([1,0],3402),([0,0],2430)],[([2,0],-486),([1,0],8262),([0,0],3888)],[([2,0],-162),([1,0],972),([0,0],162)]⟩

theorem rationalChart15S_eval (s t : ℝ) : rationalChart15S.eval (coordinateAssignment s t) = supportChart 15 s := by
  have data : (supportModel 15).rad = 0 ∧ (supportModel 15).xx = (3,0) ∧
      (supportModel 15).xy = (2,0) ∧ (supportModel 15).yy = (-3,0) ∧
      (supportModel 15).lx = (-45,0) ∧ (supportModel 15).ly = (45,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart15S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart15T : HPoly := ⟨[([0,2],-1944),([0,1],3402),([0,0],2430)],[([0,2],-486),([0,1],8262),([0,0],3888)],[([0,2],-162),([0,1],972),([0,0],162)]⟩

theorem rationalChart15T_eval (s t : ℝ) : rationalChart15T.eval (coordinateAssignment s t) = supportChart 15 t := by
  have data : (supportModel 15).rad = 0 ∧ (supportModel 15).xx = (3,0) ∧
      (supportModel 15).xy = (2,0) ∧ (supportModel 15).yy = (-3,0) ∧
      (supportModel 15).lx = (-45,0) ∧ (supportModel 15).ly = (45,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart15T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart16S : HPoly := ⟨[([2,0],1944),([1,0],11178),([0,0],6318)],[([2,0],486),([1,0],6318),([0,0],4860)],[([2,0],162),([1,0],972),([0,0],-162)]⟩

theorem rationalChart16S_eval (s t : ℝ) : rationalChart16S.eval (coordinateAssignment s t) = supportChart 16 s := by
  have data : (supportModel 16).rad = 0 ∧ (supportModel 16).xx = (3,0) ∧
      (supportModel 16).xy = (-2,0) ∧ (supportModel 16).yy = (-3,0) ∧
      (supportModel 16).lx = (-45,0) ∧ (supportModel 16).ly = (45,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart16S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart16T : HPoly := ⟨[([0,2],1944),([0,1],11178),([0,0],6318)],[([0,2],486),([0,1],6318),([0,0],4860)],[([0,2],162),([0,1],972),([0,0],-162)]⟩

theorem rationalChart16T_eval (s t : ℝ) : rationalChart16T.eval (coordinateAssignment s t) = supportChart 16 t := by
  have data : (supportModel 16).rad = 0 ∧ (supportModel 16).xx = (3,0) ∧
      (supportModel 16).xy = (-2,0) ∧ (supportModel 16).yy = (-3,0) ∧
      (supportModel 16).lx = (-45,0) ∧ (supportModel 16).ly = (45,0) := by decide
  obtain ⟨hr,hxx,hxy,hyy,hlx,hly⟩ := data
  norm_num [rationalChart16T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart,
    chordIndices,anchorCoords,anchor,direction,Conic.quadratic,Conic.linearAt,SupportModel.conic,
    SupportModel.sqrt,QCoeff.atRoot,hr,hxx,hxy,hyy,hlx,hly]
  constructor
  · ring
  · constructor <;> ring

def rationalChart17S : HPoly := ⟨[([1,0],1)],[([1,0],1)],[([0,0],1)]⟩

theorem rationalChart17S_eval (s t : ℝ) : rationalChart17S.eval (coordinateAssignment s t) = supportChart 17 s := by
  norm_num [rationalChart17S,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart]

def rationalChart17T : HPoly := ⟨[([0,1],1)],[([0,1],1)],[([0,0],1)]⟩

theorem rationalChart17T_eval (s t : ℝ) : rationalChart17T.eval (coordinateAssignment s t) = supportChart 17 t := by
  norm_num [rationalChart17T,HPoly.eval,coordinateAssignment,Term.eval,Exponents.eval,supportChart]
end E827.FiveAnchor
