module

public import E827FiveAnchorLean.SupportCircleLineFiberData
public import E827FiveAnchorLean.CircleLineProjectionBatch0
public import E827FiveAnchorLean.CircleLineProjectionBatch1
public import E827FiveAnchorLean.CircleLineProjectionBatch2
public import E827FiveAnchorLean.CircleLineProjectionBatch3
public import E827FiveAnchorLean.CircleLineProjectionBatch4
public import E827FiveAnchorLean.CircleLineProjectionBatch5
public import E827FiveAnchorLean.CircleLineProjectionBatch6
public import E827FiveAnchorLean.CircleLineProjectionBatch7
public import E827FiveAnchorLean.CircleLineProjectionBatch8
public import E827FiveAnchorLean.CircleLineProjectionBatch9
public import E827FiveAnchorLean.CircleLineProjectionBatch10
public import E827FiveAnchorLean.CircleLineProjectionBatch11
public import E827FiveAnchorLean.CircleLineProjectionBatch12
public import E827FiveAnchorLean.CircleLineProjectionBatch13
public import E827FiveAnchorLean.CircleLineProjectionBatch14
public import E827FiveAnchorLean.CircleLineProjectionBatch15
public import E827FiveAnchorLean.CircleLineProjectionBatch16
public import E827FiveAnchorLean.CircleLineProjectionBatch17
public import E827FiveAnchorLean.CircleLineProjectionBatch18
public import E827FiveAnchorLean.CircleLineProjectionBatch19
public import E827FiveAnchorLean.CircleLineProjectionBatch20
public import E827FiveAnchorLean.CircleLineProjectionBatch21
public import E827FiveAnchorLean.CircleLineProjectionBatch22
public import E827FiveAnchorLean.CircleLineProjectionBatch23
public import E827FiveAnchorLean.CircleLineProjectionBatch24
public import E827FiveAnchorLean.CircleLineProjectionBatch25
public import E827FiveAnchorLean.CircleLineProjectionBatch26
public import E827FiveAnchorLean.CircleLineProjectionBatch27
public import E827FiveAnchorLean.CircleLineProjectionBatch28
public import E827FiveAnchorLean.CircleLineProjectionBatch29
public import E827FiveAnchorLean.CircleLineProjectionBatch30
public import E827FiveAnchorLean.CircleLineProjectionBatch31
public import E827FiveAnchorLean.CircleLineProjectionBatch32
public import E827FiveAnchorLean.CircleLineProjectionBatch33
public import E827FiveAnchorLean.CircleLineProjectionBatch34
public import E827FiveAnchorLean.CircleLineProjectionBatch35
public import E827FiveAnchorLean.CircleLineProjectionBatch36
public import E827FiveAnchorLean.CircleLineProjectionBatch37
public import E827FiveAnchorLean.CircleLineProjectionBatch38
public import E827FiveAnchorLean.CircleLineProjectionBatch39

@[expose] public section

open EuclideanGeometry
open scoped EuclideanGeometry

namespace E827.FiveAnchor

open Certificate

set_option maxHeartbeats 0
set_option maxRecDepth 32768

def circleLineProjectionWindows : List (List Sparse) :=
  [circleLineWindow1.candidates circleLineGuards,circleLineWindow7.candidates circleLineGuards]

def circleLineTable : SupportProjectionTable := ⟨0,[circleLineFiber0, circleLineFiber1, circleLineFiber2, circleLineFiber3, circleLineFiber4, circleLineFiber5, circleLineFiber6, circleLineFiber7, circleLineFiber8, circleLineFiber9, circleLineFiber10, circleLineFiber11, circleLineFiber12, circleLineFiber13, circleLineFiber14, circleLineFiber15, circleLineFiber16, circleLineFiber17, circleLineFiber18, circleLineFiber19, circleLineFiber20, circleLineFiber21, circleLineFiber22, circleLineFiber23, circleLineFiber24, circleLineFiber25, circleLineFiber26, circleLineFiber27, circleLineFiber28, circleLineFiber29, circleLineFiber30, circleLineFiber31, circleLineFiber32, circleLineFiber33, circleLineFiber34, circleLineFiber35, circleLineFiber36, circleLineFiber37, circleLineFiber38, circleLineFiber39]⟩

theorem circleLineTable_count :
    (circleLineTable.fibers.map fun f => f.branches.length).sum = 1560 := by decide

theorem circleLineTable_keys : circleLineTable.fibers.map SupportProjectionFiber.factor =
    circleLineWindow1.candidates circleLineGuards := by decide

theorem circleLineTable_checked : circleLineTable.check circleLineProjectionWindows = true := by
  have fiberCheck0 : circleLineFiber0.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber0.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber0.branches.all (SupportProjectionBranch.check circleLineFiber0.factor)) = true
    have key : circleLineFiber0.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber0_checked]
    rfl
  have fiberCheck1 : circleLineFiber1.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber1.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber1.branches.all (SupportProjectionBranch.check circleLineFiber1.factor)) = true
    have key : circleLineFiber1.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber1_checked]
    rfl
  have fiberCheck2 : circleLineFiber2.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber2.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber2.branches.all (SupportProjectionBranch.check circleLineFiber2.factor)) = true
    have key : circleLineFiber2.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber2_checked]
    rfl
  have fiberCheck3 : circleLineFiber3.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber3.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber3.branches.all (SupportProjectionBranch.check circleLineFiber3.factor)) = true
    have key : circleLineFiber3.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber3_checked]
    rfl
  have fiberCheck4 : circleLineFiber4.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber4.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber4.branches.all (SupportProjectionBranch.check circleLineFiber4.factor)) = true
    have key : circleLineFiber4.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber4_checked]
    rfl
  have fiberCheck5 : circleLineFiber5.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber5.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber5.branches.all (SupportProjectionBranch.check circleLineFiber5.factor)) = true
    have key : circleLineFiber5.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber5_checked]
    rfl
  have fiberCheck6 : circleLineFiber6.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber6.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber6.branches.all (SupportProjectionBranch.check circleLineFiber6.factor)) = true
    have key : circleLineFiber6.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber6_checked]
    rfl
  have fiberCheck7 : circleLineFiber7.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber7.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber7.branches.all (SupportProjectionBranch.check circleLineFiber7.factor)) = true
    have key : circleLineFiber7.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber7_checked]
    rfl
  have fiberCheck8 : circleLineFiber8.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber8.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber8.branches.all (SupportProjectionBranch.check circleLineFiber8.factor)) = true
    have key : circleLineFiber8.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber8_checked]
    rfl
  have fiberCheck9 : circleLineFiber9.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber9.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber9.branches.all (SupportProjectionBranch.check circleLineFiber9.factor)) = true
    have key : circleLineFiber9.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber9_checked]
    rfl
  have fiberCheck10 : circleLineFiber10.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber10.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber10.branches.all (SupportProjectionBranch.check circleLineFiber10.factor)) = true
    have key : circleLineFiber10.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber10_checked]
    rfl
  have fiberCheck11 : circleLineFiber11.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber11.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber11.branches.all (SupportProjectionBranch.check circleLineFiber11.factor)) = true
    have key : circleLineFiber11.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber11_checked]
    rfl
  have fiberCheck12 : circleLineFiber12.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber12.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber12.branches.all (SupportProjectionBranch.check circleLineFiber12.factor)) = true
    have key : circleLineFiber12.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber12_checked]
    rfl
  have fiberCheck13 : circleLineFiber13.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber13.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber13.branches.all (SupportProjectionBranch.check circleLineFiber13.factor)) = true
    have key : circleLineFiber13.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber13_checked]
    rfl
  have fiberCheck14 : circleLineFiber14.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber14.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber14.branches.all (SupportProjectionBranch.check circleLineFiber14.factor)) = true
    have key : circleLineFiber14.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber14_checked]
    rfl
  have fiberCheck15 : circleLineFiber15.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber15.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber15.branches.all (SupportProjectionBranch.check circleLineFiber15.factor)) = true
    have key : circleLineFiber15.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber15_checked]
    rfl
  have fiberCheck16 : circleLineFiber16.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber16.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber16.branches.all (SupportProjectionBranch.check circleLineFiber16.factor)) = true
    have key : circleLineFiber16.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber16_checked]
    rfl
  have fiberCheck17 : circleLineFiber17.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber17.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber17.branches.all (SupportProjectionBranch.check circleLineFiber17.factor)) = true
    have key : circleLineFiber17.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber17_checked]
    rfl
  have fiberCheck18 : circleLineFiber18.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber18.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber18.branches.all (SupportProjectionBranch.check circleLineFiber18.factor)) = true
    have key : circleLineFiber18.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber18_checked]
    rfl
  have fiberCheck19 : circleLineFiber19.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber19.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber19.branches.all (SupportProjectionBranch.check circleLineFiber19.factor)) = true
    have key : circleLineFiber19.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber19_checked]
    rfl
  have fiberCheck20 : circleLineFiber20.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber20.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber20.branches.all (SupportProjectionBranch.check circleLineFiber20.factor)) = true
    have key : circleLineFiber20.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber20_checked]
    rfl
  have fiberCheck21 : circleLineFiber21.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber21.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber21.branches.all (SupportProjectionBranch.check circleLineFiber21.factor)) = true
    have key : circleLineFiber21.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber21_checked]
    rfl
  have fiberCheck22 : circleLineFiber22.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber22.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber22.branches.all (SupportProjectionBranch.check circleLineFiber22.factor)) = true
    have key : circleLineFiber22.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber22_checked]
    rfl
  have fiberCheck23 : circleLineFiber23.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber23.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber23.branches.all (SupportProjectionBranch.check circleLineFiber23.factor)) = true
    have key : circleLineFiber23.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber23_checked]
    rfl
  have fiberCheck24 : circleLineFiber24.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber24.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber24.branches.all (SupportProjectionBranch.check circleLineFiber24.factor)) = true
    have key : circleLineFiber24.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber24_checked]
    rfl
  have fiberCheck25 : circleLineFiber25.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber25.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber25.branches.all (SupportProjectionBranch.check circleLineFiber25.factor)) = true
    have key : circleLineFiber25.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber25_checked]
    rfl
  have fiberCheck26 : circleLineFiber26.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber26.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber26.branches.all (SupportProjectionBranch.check circleLineFiber26.factor)) = true
    have key : circleLineFiber26.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber26_checked]
    rfl
  have fiberCheck27 : circleLineFiber27.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber27.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber27.branches.all (SupportProjectionBranch.check circleLineFiber27.factor)) = true
    have key : circleLineFiber27.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber27_checked]
    rfl
  have fiberCheck28 : circleLineFiber28.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber28.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber28.branches.all (SupportProjectionBranch.check circleLineFiber28.factor)) = true
    have key : circleLineFiber28.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber28_checked]
    rfl
  have fiberCheck29 : circleLineFiber29.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber29.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber29.branches.all (SupportProjectionBranch.check circleLineFiber29.factor)) = true
    have key : circleLineFiber29.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber29_checked]
    rfl
  have fiberCheck30 : circleLineFiber30.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber30.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber30.branches.all (SupportProjectionBranch.check circleLineFiber30.factor)) = true
    have key : circleLineFiber30.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber30_checked]
    rfl
  have fiberCheck31 : circleLineFiber31.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber31.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber31.branches.all (SupportProjectionBranch.check circleLineFiber31.factor)) = true
    have key : circleLineFiber31.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber31_checked]
    rfl
  have fiberCheck32 : circleLineFiber32.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber32.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber32.branches.all (SupportProjectionBranch.check circleLineFiber32.factor)) = true
    have key : circleLineFiber32.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber32_checked]
    rfl
  have fiberCheck33 : circleLineFiber33.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber33.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber33.branches.all (SupportProjectionBranch.check circleLineFiber33.factor)) = true
    have key : circleLineFiber33.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber33_checked]
    rfl
  have fiberCheck34 : circleLineFiber34.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber34.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber34.branches.all (SupportProjectionBranch.check circleLineFiber34.factor)) = true
    have key : circleLineFiber34.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber34_checked]
    rfl
  have fiberCheck35 : circleLineFiber35.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber35.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber35.branches.all (SupportProjectionBranch.check circleLineFiber35.factor)) = true
    have key : circleLineFiber35.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber35_checked]
    rfl
  have fiberCheck36 : circleLineFiber36.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber36.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber36.branches.all (SupportProjectionBranch.check circleLineFiber36.factor)) = true
    have key : circleLineFiber36.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber36_checked]
    rfl
  have fiberCheck37 : circleLineFiber37.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber37.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber37.branches.all (SupportProjectionBranch.check circleLineFiber37.factor)) = true
    have key : circleLineFiber37.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber37_checked]
    rfl
  have fiberCheck38 : circleLineFiber38.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber38.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber38.branches.all (SupportProjectionBranch.check circleLineFiber38.factor)) = true
    have key : circleLineFiber38.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber38_checked]
    rfl
  have fiberCheck39 : circleLineFiber39.check circleLineProjectionWindows = true := by
    change (decide (circleLineFiber39.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards) &&
      circleLineFiber39.branches.all (SupportProjectionBranch.check circleLineFiber39.factor)) = true
    have key : circleLineFiber39.branches.map SupportProjectionBranch.otherFactor =
      circleLineWindow7.candidates circleLineGuards := by decide
    rw [key,circleLineFiber39_checked]
    rfl
  change (decide (circleLineTable.fibers.map SupportProjectionFiber.factor =
    circleLineWindow1.candidates circleLineGuards) &&
    circleLineTable.fibers.all (SupportProjectionFiber.check circleLineProjectionWindows)) = true
  rw [circleLineTable_keys]
  simp only [decide_true,Bool.true_and,circleLineTable,List.all_cons,List.all_nil,fiberCheck0,
    fiberCheck1,
    fiberCheck2,
    fiberCheck3,
    fiberCheck4,
    fiberCheck5,
    fiberCheck6,
    fiberCheck7,
    fiberCheck8,
    fiberCheck9,
    fiberCheck10,
    fiberCheck11,
    fiberCheck12,
    fiberCheck13,
    fiberCheck14,
    fiberCheck15,
    fiberCheck16,
    fiberCheck17,
    fiberCheck18,
    fiberCheck19,
    fiberCheck20,
    fiberCheck21,
    fiberCheck22,
    fiberCheck23,
    fiberCheck24,
    fiberCheck25,
    fiberCheck26,
    fiberCheck27,
    fiberCheck28,
    fiberCheck29,
    fiberCheck30,
    fiberCheck31,
    fiberCheck32,
    fiberCheck33,
    fiberCheck34,
    fiberCheck35,
    fiberCheck36,
    fiberCheck37,
    fiberCheck38,
    fiberCheck39]

theorem circleLine_finite_parameters {S : Finset ℝ²} (gp : InGeneralPosition (S : Set ℝ²))
    (bad : Bad S) (ha : ∀ i, anchor i ∈ S) (s t : ℝ)
    (hp : (supportChart 10 s).toPlane ∈ S) (hq : (supportChart 17 t).toPlane ∈ S)
    (hna : ∀ i, anchor i ≠ (supportChart 10 s).toPlane)
    (hnb : ∀ i, anchor i ≠ (supportChart 17 t).toPlane)
    (hne : (supportChart 10 s).toPlane ≠ (supportChart 17 t).toPlane)
    (offp : (supportChart 10 s).toPlane 0 * (supportChart 10 s).toPlane 1 ≠ 36)
    (offq : (supportChart 17 t).toPlane 0 * (supportChart 17 t).toPlane 1 ≠ 36) :
    (s,t) ∈ circleLineTable.grid := by
  apply circleLineTable.mem_grid circleLineTable_checked
  intro fs hfs
  simp only [circleLineProjectionWindows,List.mem_cons,List.not_mem_nil,or_false] at hfs
  rcases hfs with rfl | rfl
  · exact circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq
      (w := circleLineWindow1) (by simp [circleLineWindows])
  · exact circleLine_candidate_zero gp bad ha s t hp hq hna hnb hne offp offq
      (w := circleLineWindow7) (by simp [circleLineWindows])

end E827.FiveAnchor
