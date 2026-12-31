import HardKernel34343976960
import HardUsed34343976960
namespace E827Hard.M34343976960
set_option maxRecDepth 30000
set_option maxHeartbeats 0
set_option linter.unusedVariables false
theorem no_selected_inputs (v : Vars) (h : ∀ i : Fin 48, Input v (used i)) : False := by
  have raw41 : Input v 41 := h 0
  have raw61 : Input v 61 := h 1
  have raw62 : Input v 62 := h 2
  have raw78 : Input v 78 := h 3
  have raw98 : Input v 98 := h 4
  have raw114 : Input v 114 := h 5
  have raw115 : Input v 115 := h 6
  have raw129 : Input v 129 := h 7
  have raw131 : Input v 131 := h 8
  have raw132 : Input v 132 := h 9
  have raw176 : Input v 176 := h 10
  have raw177 : Input v 177 := h 11
  have raw178 : Input v 178 := h 12
  have raw227 : Input v 227 := h 13
  have raw243 : Input v 243 := h 14
  have raw375 : Input v 375 := h 15
  have raw404 : Input v 404 := h 16
  have raw408 : Input v 408 := h 17
  have raw424 : Input v 424 := h 18
  have raw429 : Input v 429 := h 19
  have raw463 : Input v 463 := h 20
  have raw464 : Input v 464 := h 21
  have raw504 : Input v 504 := h 22
  have raw510 : Input v 510 := h 23
  have raw519 : Input v 519 := h 24
  have raw522 : Input v 522 := h 25
  have raw636 : Input v 636 := h 26
  have raw641 : Input v 641 := h 27
  have raw837 : Input v 837 := h 28
  have raw900 : Input v 900 := h 29
  have raw902 : Input v 902 := h 30
  have raw944 : Input v 944 := h 31
  have raw960 : Input v 960 := h 32
  have raw965 : Input v 965 := h 33
  have raw966 : Input v 966 := h 34
  have raw967 : Input v 967 := h 35
  have raw973 : Input v 973 := h 36
  have raw975 : Input v 975 := h 37
  have raw1040 : Input v 1040 := h 38
  have raw1290 : Input v 1290 := h 39
  have raw1632 : Input v 1632 := h 40
  have raw1633 : Input v 1633 := h 41
  have raw1852 : Input v 1852 := h 42
  have raw1853 : Input v 1853 := h 43
  have raw2165 : Input v 2165 := h 44
  have raw2166 : Input v 2166 := h 45
  have raw2171 : Input v 2171 := h 46
  have raw2180 : Input v 2180 := h 47
  apply no_assignment (valuation v)
  · exact ⟨valid655 v, valid657 v, valid3442 v, valid3446 v, valid7210 v, valid7212 v, valid7215 v, valid7225 v, valid7227 v, valid9613 v, valid9617 v, valid9622 v, valid9625 v, valid9629 v, valid13158 v, valid13160 v, valid13179 v, valid13182 v, valid13184 v, valid13194 v, valid13196 v, valid13206 v, valid13208 v, valid13222 v⟩
  · exact ⟨valid13224 v, valid13226 v, valid13236 v, valid13238 v, valid13247 v, valid13248 v, valid13251 v, valid13259 v, valid13269 v, valid13271 v, valid13285 v, valid13293 v, valid13295 v, valid13304 v, valid13314 v, valid13316 v, valid13326 v, valid13328 v, valid13338 v, valid13340 v, valid13349 v, valid13359 v, valid13361 v, valid13371 v⟩
  · exact ⟨valid13373 v, valid13383 v, valid13385 v, valid13394 v, valid13404 v, valid13406 v, valid13416 v, valid13418 v, valid13428 v, valid13430 v, valid13439 v, valid13468 v, valid14454 v, valid14456 v, valid14466 v, valid14468 v, valid14481 v, valid14496 v, valid14499 v, valid14501 v, valid14511 v, valid14513 v, valid14527 v, valid14535 v⟩
  · exact ⟨valid14543 v, valid14546 v, valid14555 v, valid14558 v, valid14568 v, valid14570 v, valid14579 v, valid14588 v, valid14591 v, valid14596 v, valid14608 v, valid14613 v, valid14615 v, valid14629 v, valid14633 v, valid14636 v, valid14642 v, valid14646 v, valid14648 v, valid14658 v, valid14660 v, valid14673 v, valid14698 v, valid16487 v⟩
  · exact ⟨valid16490 v, valid16499 v, valid16502 v, valid16512 v, valid16514 v, valid16523 v, valid16532 v, valid16535 v, valid16544 v, valid16547 v, valid16557 v, valid16559 v, valid16568 v, valid16577 v, valid16580 v, valid16589 v, valid16592 v, valid16602 v, valid16604 v, valid16615 v, valid16622 v, valid16625 v, valid16642 v, valid16650 v⟩
  · exact ⟨valid16660 v, valid16667 v, valid16670 v, valid16679 v, valid16682 v, valid16692 v, valid16694 v, valid16707 v, valid16732 v, (fun contra => contra (input41 v raw41)), (fun contra => contra (input61 v raw61)), (fun contra => contra (input62 v raw62)), (fun contra => contra (input78 v raw78)), (fun contra => contra (input98 v raw98)), (fun contra => contra (input114 v raw114)), (fun contra => contra (input115 v raw115)), (fun contra => contra (input129 v raw129)), (fun contra => contra (input131 v raw131)), (fun contra => contra (input132 v raw132)), (fun contra => contra (input176 v raw176)), (fun contra => contra (input177 v raw177)), (fun contra => contra (input178 v raw178)), (fun contra => contra (input227 v raw227)), (fun contra => contra (input243 v raw243))⟩
  · exact ⟨(fun contra => contra (input375 v raw375)), (fun contra => contra (input404 v raw404)), (fun contra => contra (input408 v raw408)), (fun contra => contra (input424 v raw424)), (fun contra => contra (input429 v raw429)), (fun contra => contra (input463 v raw463)), (fun contra => contra (input464 v raw464)), (fun contra => contra (input504 v raw504)), (fun contra => contra (input510 v raw510)), (fun contra => contra (input519 v raw519)), (fun contra => contra (input522 v raw522)), (fun contra => contra (input636 v raw636)), (fun contra => contra (input641 v raw641)), (fun contra => contra (input837 v raw837)), (fun contra => contra (input900 v raw900)), (fun contra => contra (input902 v raw902)), (fun contra => contra (input944 v raw944)), (fun contra => contra (input960 v raw960)), (fun contra => contra (input965 v raw965)), (fun contra => contra (input966 v raw966)), (fun contra => contra (input967 v raw967)), (fun contra => contra (input973 v raw973)), (fun contra => contra (input975 v raw975)), (fun contra => contra (input1040 v raw1040))⟩
  · exact ⟨(fun contra => contra (input1290 v raw1290)), (fun contra => contra (input1632 v raw1632)), (fun contra => contra (input1633 v raw1633)), (fun contra => contra (input1852 v raw1852)), (fun contra => contra (input1853 v raw1853)), (fun contra => contra (input2165 v raw2165)), (fun contra => contra (input2166 v raw2166)), (fun contra => contra (input2171 v raw2171)), (fun contra => contra (input2180 v raw2180)), valid19048 v, valid19049 v, valid19050 v, valid19051 v, valid19052 v, valid19053 v, valid19054 v, valid19055 v, valid19056 v, valid19057 v, valid19058 v, valid19059 v, valid19060 v, valid19061 v, valid19062 v⟩
  · exact ⟨valid19063 v, valid19064 v, valid19065 v, valid19066 v, valid19067 v, valid19068 v, valid19069 v, valid19070 v, valid19071 v, valid19072 v, valid19073 v, valid19074 v, valid19075 v, valid19076 v, valid19077 v, valid19078 v, valid19079 v, valid19080 v, valid19081 v, valid19082 v, valid19083 v, valid19084 v, valid19085 v, valid19086 v⟩
  · exact ⟨valid19087 v, valid19088 v, valid19089 v, valid19090 v, valid19091 v, valid19092 v, valid19094 v, valid19095 v, valid19096 v, valid19097 v, valid19098 v, valid19099 v, valid19100 v, valid19101 v, valid19102 v, valid19103 v, valid19104 v⟩
#print axioms no_selected_inputs
end E827Hard.M34343976960
