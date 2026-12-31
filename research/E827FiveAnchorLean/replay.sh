#!/bin/sh
set -eu
case "$#:$*" in
  '0:'|'1:core') mode=core ;;
  '1:roots'|'1:projections'|'1:circle-line'|'1:rational-windows'|'1:radical-norms'|'1:all') mode=$1 ;;
  *) printf 'Usage: %s [core|roots|projections|circle-line|rational-windows|radical-norms|all]\n' "$0" >&2; exit 2 ;;
esac
jobs=${E827_JOBS:-4}
case "$jobs" in ''|*[!0-9]*|0) printf 'E827_JOBS must be a positive integer.\n' >&2; exit 2 ;; esac
src=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
build=$(mktemp -d "${TMPDIR:-/tmp}/e827-five-anchor-lean.XXXXXXXX")
trap 'rm -rf -- "$build"' EXIT HUP INT TERM
mkdir -p "$build/E827FiveAnchorLean"
cd "$src/../E827Submission"
lake env sh -ec '
  export E827_BUILD=$1
  mode=$2
  jobs=$3
  export LEAN_PATH="$E827_BUILD:$LEAN_PATH"
  buildModule() {
    module=$1
    printf "Building %s\n" "$module"
    lean -s 131072 --root=.. -o "$E827_BUILD/E827FiveAnchorLean/$module.olean" \
      "../E827FiveAnchorLean/$module.lean"
  }
  buildBatches() {
    prefix=$1
    last=$2
    i=0
    while [ "$i" -le "$last" ]; do
      printf "%s%s\n" "$prefix" "$i"
      i=$((i+1))
    done | xargs -P "$jobs" -I {} sh -ec '"'"'
      module=$1
      printf "Building %s\n" "$module"
      lean -s 131072 --root=.. -o "$E827_BUILD/E827FiveAnchorLean/$module.olean" \
        "../E827FiveAnchorLean/$module.lean"
    '"'"' sh {}
  }
  for module in Geometry Finite Sparse Interval Conic Statement WindowPolynomial \
      WindowData WindowCheck WindowGuards SupportData SupportCheck AnchorWindowUse \
      Elimination ModularProjection Dense RootIsolation PairWindows SupportChart SupportPairs SupportWindow Scale \
      JoinedRadicals CurveWeightData CurveWeights Packed PackedProjection ProjectionCompact \
      ProjectionSemantic ProjectionExample SupportPolynomials SupportGuards FactoredExpressions \
      GuardedWindow SupportWindowExampleData SupportWindowExample SupportCircleLineData SupportCircleLine \
      SupportProjectionCover RationalFiber SupportCircleLineFiberData; do
    buildModule "$module"
  done
  if [ "$mode" = roots ] || [ "$mode" = all ]; then
    buildBatches RootBatch 23
    buildModule RootPairCover
    buildModule SupportPairRoots
  fi
  if [ "$mode" = projections ] || [ "$mode" = all ]; then
    buildBatches ProjectionBatch 71
    buildModule ProjectionCover
    buildModule Reduction
    buildBatches CircleLineProjectionBatch 39
    buildModule SupportCircleLineProjection
  fi
  if [ "$mode" = circle-line ] || [ "$mode" = projections ] || [ "$mode" = all ]; then
    buildModule WindowIntersection
    buildModule ModularWindowCut
    buildBatches CircleLineCut 45
    buildModule SupportCircleLineExcluded
  fi
  if [ "$mode" = circle-line ] || [ "$mode" = projections ] || [ "$mode" = rational-windows ] || [ "$mode" = all ]; then
    buildModule DiagonalWindows
    buildModule DiagonalCircle11
    buildModule DiagonalCircle12
    buildModule DiagonalCircleDegeneracies
  fi
  if [ "$mode" = circle-line ] || [ "$mode" = projections ] || [ "$mode" = all ]; then
    buildModule DiagonalElimination
    buildBatches Diagonal11Cut 48
    buildModule Diagonal11Excluded
    buildBatches Diagonal12Cut 47
    buildModule Diagonal12Excluded
  fi
  if [ "$mode" = radical-norms ] || [ "$mode" = all ]; then
    buildModule RadicalNorm
    buildModule RadicalBlocks
    for module in NormPair1And2 NormPair1And13 NormPair1And14 NormPair2And13 NormPair2And14 \
        NormPair13And14 NormPair6And7 NormPair8And9; do
      buildModule "$module"
    done
  fi
  if [ "$mode" = rational-windows ] || [ "$mode" = all ]; then
    buildModule RationalPairWindows
    buildModule RationalCharts
    for sourceFile in ../E827FiveAnchorLean/RationalPair[0-9]*And[0-9]*.lean; do
      module=${sourceFile##*/}
      buildModule "${module%.lean}"
    done
    buildModule RationalPairIndex
  fi
  if [ "$mode" = all ]; then
    buildModule PairBoxCoverage
    buildModule Pair0And5Translation
    buildModule Pair0And5Boxes
    buildBatches Pair0And5Cut 50
    buildModule Pair0And5Cover
    buildModule CircleLineThirdTargets
    buildModule DiagonalThirdTargets
    buildModule DiagonalSeven
  fi
' sh "$build" "$mode" "$jobs"
