import HardKernel34352390144
import HardUsed34352390144
namespace E827Hard.M34352390144
set_option maxRecDepth 30000
set_option maxHeartbeats 0
set_option linter.unusedVariables false
theorem no_selected_inputs (v : Vars) (h : ∀ i : Fin 110, Input v (used i)) : False := by
  have raw0 : Input v 0 := h 0
  have raw6 : Input v 6 := h 1
  have raw18 : Input v 18 := h 2
  have raw19 : Input v 19 := h 3
  have raw20 : Input v 20 := h 4
  have raw36 : Input v 36 := h 5
  have raw39 : Input v 39 := h 6
  have raw40 : Input v 40 := h 7
  have raw41 : Input v 41 := h 8
  have raw53 : Input v 53 := h 9
  have raw59 : Input v 59 := h 10
  have raw60 : Input v 60 := h 11
  have raw61 : Input v 61 := h 12
  have raw62 : Input v 62 := h 13
  have raw78 : Input v 78 := h 14
  have raw80 : Input v 80 := h 15
  have raw90 : Input v 90 := h 16
  have raw92 : Input v 92 := h 17
  have raw93 : Input v 93 := h 18
  have raw97 : Input v 97 := h 19
  have raw99 : Input v 99 := h 20
  have raw100 : Input v 100 := h 21
  have raw110 : Input v 110 := h 22
  have raw111 : Input v 111 := h 23
  have raw112 : Input v 112 := h 24
  have raw121 : Input v 121 := h 25
  have raw126 : Input v 126 := h 26
  have raw129 : Input v 129 := h 27
  have raw130 : Input v 130 := h 28
  have raw169 : Input v 169 := h 29
  have raw174 : Input v 174 := h 30
  have raw175 : Input v 175 := h 31
  have raw176 : Input v 176 := h 32
  have raw196 : Input v 196 := h 33
  have raw205 : Input v 205 := h 34
  have raw221 : Input v 221 := h 35
  have raw235 : Input v 235 := h 36
  have raw236 : Input v 236 := h 37
  have raw238 : Input v 238 := h 38
  have raw249 : Input v 249 := h 39
  have raw276 : Input v 276 := h 40
  have raw279 : Input v 279 := h 41
  have raw293 : Input v 293 := h 42
  have raw295 : Input v 295 := h 43
  have raw318 : Input v 318 := h 44
  have raw319 : Input v 319 := h 45
  have raw357 : Input v 357 := h 46
  have raw375 : Input v 375 := h 47
  have raw401 : Input v 401 := h 48
  have raw402 : Input v 402 := h 49
  have raw411 : Input v 411 := h 50
  have raw421 : Input v 421 := h 51
  have raw463 : Input v 463 := h 52
  have raw504 : Input v 504 := h 53
  have raw510 : Input v 510 := h 54
  have raw515 : Input v 515 := h 55
  have raw519 : Input v 519 := h 56
  have raw522 : Input v 522 := h 57
  have raw524 : Input v 524 := h 58
  have raw636 : Input v 636 := h 59
  have raw641 : Input v 641 := h 60
  have raw746 : Input v 746 := h 61
  have raw750 : Input v 750 := h 62
  have raw753 : Input v 753 := h 63
  have raw755 : Input v 755 := h 64
  have raw837 : Input v 837 := h 65
  have raw839 : Input v 839 := h 66
  have raw900 : Input v 900 := h 67
  have raw902 : Input v 902 := h 68
  have raw944 : Input v 944 := h 69
  have raw945 : Input v 945 := h 70
  have raw947 : Input v 947 := h 71
  have raw949 : Input v 949 := h 72
  have raw950 : Input v 950 := h 73
  have raw960 : Input v 960 := h 74
  have raw964 : Input v 964 := h 75
  have raw973 : Input v 973 := h 76
  have raw1086 : Input v 1086 := h 77
  have raw1366 : Input v 1366 := h 78
  have raw1418 : Input v 1418 := h 79
  have raw1456 : Input v 1456 := h 80
  have raw1457 : Input v 1457 := h 81
  have raw1458 : Input v 1458 := h 82
  have raw1514 : Input v 1514 := h 83
  have raw1646 : Input v 1646 := h 84
  have raw1666 : Input v 1666 := h 85
  have raw1678 : Input v 1678 := h 86
  have raw1688 : Input v 1688 := h 87
  have raw1900 : Input v 1900 := h 88
  have raw2008 : Input v 2008 := h 89
  have raw2009 : Input v 2009 := h 90
  have raw2064 : Input v 2064 := h 91
  have raw2120 : Input v 2120 := h 92
  have raw2162 : Input v 2162 := h 93
  have raw2163 : Input v 2163 := h 94
  have raw2164 : Input v 2164 := h 95
  have raw2165 : Input v 2165 := h 96
  have raw2166 : Input v 2166 := h 97
  have raw2167 : Input v 2167 := h 98
  have raw2168 : Input v 2168 := h 99
  have raw2169 : Input v 2169 := h 100
  have raw2171 : Input v 2171 := h 101
  have raw2172 : Input v 2172 := h 102
  have raw2173 : Input v 2173 := h 103
  have raw2174 : Input v 2174 := h 104
  have raw2175 : Input v 2175 := h 105
  have raw2176 : Input v 2176 := h 106
  have raw2180 : Input v 2180 := h 107
  have raw2181 : Input v 2181 := h 108
  have raw2182 : Input v 2182 := h 109
  apply no_assignment (valuation v)
  · exact ⟨valid1186 v, valid1188 v, valid4291 v, valid4293 v, valid4876 v, valid4878 v, valid5305 v, valid5307 v, valid5310 v, valid5320 v, valid5322 v, valid5326 v, valid5330 v, valid5941 v, valid5945 v, valid7378 v, valid7380 v, valid7603 v, valid7607 v, valid7732 v, valid7734 v, valid7840 v, valid7842 v, valid10147 v⟩
  · exact ⟨valid10151 v, valid11308 v, valid11312 v, valid11317 v, valid11320 v, valid11324 v, valid11917 v, valid11919 v, valid12514 v, valid12516 v, valid12960 v, valid12962 v, valid12963 v, valid12964 v, valid12965 v, valid12972 v, valid12974 v, valid12975 v, valid12983 v, valid12984 v, valid12986 v, valid12988 v, valid12989 v, valid12995 v⟩
  · exact ⟨valid12998 v, valid13007 v, valid13008 v, valid13010 v, valid13011 v, valid13012 v, valid13014 v, valid13015 v, valid13016 v, valid13024 v, valid13025 v, valid13026 v, valid13028 v, valid13038 v, valid13040 v, valid13041 v, valid13049 v, valid13050 v, valid13052 v, valid13061 v, valid13062 v, valid13064 v, valid13073 v, valid13074 v⟩
  · exact ⟨valid13076 v, valid13080 v, valid13081 v, valid13082 v, valid13090 v, valid13091 v, valid13092 v, valid13094 v, valid13095 v, valid13103 v, valid13104 v, valid13106 v, valid13107 v, valid13115 v, valid13116 v, valid13118 v, valid13127 v, valid13128 v, valid13130 v, valid13140 v, valid13142 v, valid13146 v, valid13147 v, valid13148 v⟩
  · exact ⟨valid13156 v, valid13158 v, valid13160 v, valid13170 v, valid13172 v, valid13185 v, valid13200 v, valid13203 v, valid13205 v, valid13215 v, valid13217 v, valid13231 v, valid13245 v, valid13248 v, valid13250 v, valid13260 v, valid13262 v, valid13265 v, valid13272 v, valid13277 v, valid13283 v, valid13293 v, valid13295 v, valid13300 v⟩
  · exact ⟨valid13304 v, valid13305 v, valid13307 v, valid13317 v, valid13319 v, valid13328 v, valid13338 v, valid13340 v, valid13349 v, valid13350 v, valid13352 v, valid13358 v, valid13362 v, valid13364 v, valid13373 v, valid13402 v, valid13404 v, valid13406 v, valid13416 v, valid13418 v, valid13431 v, valid13446 v, valid13449 v, valid13451 v⟩
  · exact ⟨valid13461 v, valid13463 v, valid13477 v, valid13491 v, valid13494 v, valid13496 v, valid13505 v, valid13506 v, valid13508 v, valid13518 v, valid13520 v, valid13529 v, valid13539 v, valid13541 v, valid13546 v, valid13550 v, valid13553 v, valid13563 v, valid13565 v, valid13574 v, valid13584 v, valid13586 v, valid13595 v, valid13596 v⟩
  · exact ⟨valid13598 v, valid13608 v, valid13610 v, valid13625 v, valid13648 v, valid13650 v, valid13652 v, valid13662 v, valid13664 v, valid13677 v, valid13692 v, valid13695 v, valid13697 v, valid13707 v, valid13709 v, valid13723 v, valid13737 v, valid13740 v, valid13742 v, valid13751 v, valid13752 v, valid13754 v, valid13757 v, valid13758 v⟩
  · exact ⟨valid13764 v, valid13769 v, valid13775 v, valid13784 v, valid13787 v, valid13804 v, valid13809 v, valid13811 v, valid13825 v, valid13829 v, valid13832 v, valid13849 v, valid13854 v, valid13856 v, valid13870 v, valid13894 v, valid13896 v, valid13898 v, valid13908 v, valid13910 v, valid13923 v, valid13938 v, valid13941 v, valid13943 v⟩
  · exact ⟨valid13953 v, valid13955 v, valid13969 v, valid13983 v, valid13986 v, valid13988 v, valid13997 v, valid13998 v, valid14000 v, valid14003 v, valid14005 v, valid14006 v, valid14010 v, valid14012 v, valid14021 v, valid14031 v, valid14033 v, valid14042 v, valid14045 v, valid14055 v, valid14057 v, valid14066 v, valid14076 v, valid14078 v⟩
  · exact ⟨valid14087 v, valid14088 v, valid14090 v, valid14095 v, valid14096 v, valid14100 v, valid14102 v, valid14111 v, valid14140 v, valid14142 v, valid14144 v, valid14154 v, valid14156 v, valid14169 v, valid14184 v, valid14187 v, valid14189 v, valid14199 v, valid14201 v, valid14215 v, valid14229 v, valid14232 v, valid14234 v, valid14243 v⟩
  · exact ⟨valid14246 v, valid14256 v, valid14258 v, valid14267 v, valid14277 v, valid14279 v, valid14288 v, valid14291 v, valid14301 v, valid14303 v, valid14312 v, valid14322 v, valid14324 v, valid14333 v, valid14336 v, valid14342 v, valid14346 v, valid14348 v, valid14363 v, valid14386 v, valid14634 v, valid14636 v, valid14646 v, valid14648 v⟩
  · exact ⟨valid14658 v, valid14660 v, valid14676 v, valid14679 v, valid14681 v, valid14691 v, valid14693 v, valid14703 v, valid14705 v, valid14721 v, valid14723 v, valid14726 v, valid14735 v, valid14736 v, valid14738 v, valid14741 v, valid14742 v, valid14748 v, valid14750 v, valid14763 v, valid14768 v, valid14771 v, valid14776 v, valid14780 v⟩
  · exact ⟨valid14783 v, valid14786 v, valid14787 v, valid14793 v, valid14795 v, valid14808 v, valid14820 v, valid14821 v, valid14822 v, valid14825 v, valid14828 v, valid14832 v, valid14833 v, valid14838 v, valid14840 v, valid14853 v, valid14878 v, valid14880 v, valid14882 v, valid14883 v, valid14891 v, valid14892 v, valid14894 v, valid14895 v⟩
  · exact ⟨valid14904 v, valid14907 v, valid14915 v, valid14925 v, valid14927 v, valid14937 v, valid14939 v, valid14949 v, valid14951 v, valid14967 v, valid14970 v, valid14972 v, valid14982 v, valid14984 v, valid14994 v, valid14996 v, valid15012 v, valid15014 v, valid15017 v, valid15026 v, valid15029 v, valid15039 v, valid15041 v, valid15050 v⟩
  · exact ⟨valid15059 v, valid15062 v, valid15071 v, valid15074 v, valid15084 v, valid15086 v, valid15095 v, valid15124 v, valid15126 v, valid15128 v, valid15137 v, valid15140 v, valid15150 v, valid15152 v, valid15161 v, valid15171 v, valid15173 v, valid15183 v, valid15185 v, valid15195 v, valid15197 v, valid15213 v, valid15216 v, valid15218 v⟩
  · exact ⟨valid15228 v, valid15230 v, valid15240 v, valid15242 v, valid15258 v, valid15260 v, valid15263 v, valid15272 v, valid15275 v, valid15285 v, valid15287 v, valid15296 v, valid15314 v, valid15317 v, valid15320 v, valid15330 v, valid15332 v, valid15341 v, valid15370 v, valid15371 v, valid15374 v, valid15384 v, valid15386 v, valid15396 v⟩
  · exact ⟨valid15399 v, valid15407 v, valid15416 v, valid15419 v, valid15429 v, valid15431 v, valid15441 v, valid15443 v, valid15459 v, valid15461 v, valid15464 v, valid15474 v, valid15476 v, valid15486 v, valid15488 v, valid15504 v, valid15514 v, valid15518 v, valid15521 v, valid15531 v, valid15533 v, valid15547 v, valid15551 v, valid15554 v⟩
  · exact ⟨valid15572 v, valid15576 v, valid15578 v, valid15592 v, valid15616 v, valid15618 v, valid15620 v, valid15630 v, valid15632 v, valid15642 v, valid15644 v, valid15654 v, valid15656 v, valid15666 v, valid15668 v, valid15682 v, valid15683 v, valid15684 v, valid15686 v, valid15687 v, valid15695 v, valid15698 v, valid15701 v, valid15707 v⟩
  · exact ⟨valid15708 v, valid15710 v, valid15719 v, valid15720 v, valid15722 v, valid15731 v, valid15732 v, valid15734 v, valid15740 v, valid15748 v, valid16487 v, valid16490 v, valid16499 v, valid16502 v, valid16512 v, valid16514 v, valid16524 v, valid16526 v, valid16535 v, valid16536 v, valid16538 v, valid16543 v, valid16552 v, valid16553 v⟩
  · exact ⟨valid16556 v, valid16557 v, valid16565 v, valid16568 v, valid16571 v, valid16577 v, valid16580 v, valid16589 v, valid16590 v, valid16592 v, valid16598 v, valid16601 v, valid16604 v, valid16618 v, valid16619 v, valid16622 v, valid16623 v, valid16624 v, valid16636 v, valid16637 v, valid16643 v, valid16644 v, valid16646 v, valid16656 v⟩
  · exact ⟨valid16658 v, valid16667 v, valid16668 v, valid16670 v, valid16684 v, (fun contra => contra (input0 v raw0)), (fun contra => contra (input6 v raw6)), (fun contra => contra (input18 v raw18)), (fun contra => contra (input19 v raw19)), (fun contra => contra (input20 v raw20)), (fun contra => contra (input36 v raw36)), (fun contra => contra (input39 v raw39)), (fun contra => contra (input40 v raw40)), (fun contra => contra (input41 v raw41)), (fun contra => contra (input53 v raw53)), (fun contra => contra (input59 v raw59)), (fun contra => contra (input60 v raw60)), (fun contra => contra (input61 v raw61)), (fun contra => contra (input62 v raw62)), (fun contra => contra (input78 v raw78)), (fun contra => contra (input80 v raw80)), (fun contra => contra (input90 v raw90)), (fun contra => contra (input92 v raw92)), (fun contra => contra (input93 v raw93))⟩
  · exact ⟨(fun contra => contra (input97 v raw97)), (fun contra => contra (input99 v raw99)), (fun contra => contra (input100 v raw100)), (fun contra => contra (input110 v raw110)), (fun contra => contra (input111 v raw111)), (fun contra => contra (input112 v raw112)), (fun contra => contra (input121 v raw121)), (fun contra => contra (input126 v raw126)), (fun contra => contra (input129 v raw129)), (fun contra => contra (input130 v raw130)), (fun contra => contra (input169 v raw169)), (fun contra => contra (input174 v raw174)), (fun contra => contra (input175 v raw175)), (fun contra => contra (input176 v raw176)), (fun contra => contra (input196 v raw196)), (fun contra => contra (input205 v raw205)), (fun contra => contra (input221 v raw221)), (fun contra => contra (input235 v raw235)), (fun contra => contra (input236 v raw236)), (fun contra => contra (input238 v raw238)), (fun contra => contra (input249 v raw249)), (fun contra => contra (input276 v raw276)), (fun contra => contra (input279 v raw279)), (fun contra => contra (input293 v raw293))⟩
  · exact ⟨(fun contra => contra (input295 v raw295)), (fun contra => contra (input318 v raw318)), (fun contra => contra (input319 v raw319)), (fun contra => contra (input357 v raw357)), (fun contra => contra (input375 v raw375)), (fun contra => contra (input401 v raw401)), (fun contra => contra (input402 v raw402)), (fun contra => contra (input411 v raw411)), (fun contra => contra (input421 v raw421)), (fun contra => contra (input463 v raw463)), (fun contra => contra (input504 v raw504)), (fun contra => contra (input510 v raw510)), (fun contra => contra (input515 v raw515)), (fun contra => contra (input519 v raw519)), (fun contra => contra (input522 v raw522)), (fun contra => contra (input524 v raw524)), (fun contra => contra (input636 v raw636)), (fun contra => contra (input641 v raw641)), (fun contra => contra (input746 v raw746)), (fun contra => contra (input750 v raw750)), (fun contra => contra (input753 v raw753)), (fun contra => contra (input755 v raw755)), (fun contra => contra (input837 v raw837)), (fun contra => contra (input839 v raw839))⟩
  · exact ⟨(fun contra => contra (input900 v raw900)), (fun contra => contra (input902 v raw902)), (fun contra => contra (input944 v raw944)), (fun contra => contra (input945 v raw945)), (fun contra => contra (input947 v raw947)), (fun contra => contra (input949 v raw949)), (fun contra => contra (input950 v raw950)), (fun contra => contra (input960 v raw960)), (fun contra => contra (input964 v raw964)), (fun contra => contra (input973 v raw973)), (fun contra => contra (input1086 v raw1086)), (fun contra => contra (input1366 v raw1366)), (fun contra => contra (input1418 v raw1418)), (fun contra => contra (input1456 v raw1456)), (fun contra => contra (input1457 v raw1457)), (fun contra => contra (input1458 v raw1458)), (fun contra => contra (input1514 v raw1514)), (fun contra => contra (input1646 v raw1646)), (fun contra => contra (input1666 v raw1666)), (fun contra => contra (input1678 v raw1678)), (fun contra => contra (input1688 v raw1688)), (fun contra => contra (input1900 v raw1900)), (fun contra => contra (input2008 v raw2008)), (fun contra => contra (input2009 v raw2009))⟩
  · exact ⟨(fun contra => contra (input2064 v raw2064)), (fun contra => contra (input2120 v raw2120)), (fun contra => contra (input2162 v raw2162)), (fun contra => contra (input2163 v raw2163)), (fun contra => contra (input2164 v raw2164)), (fun contra => contra (input2165 v raw2165)), (fun contra => contra (input2166 v raw2166)), (fun contra => contra (input2167 v raw2167)), (fun contra => contra (input2168 v raw2168)), (fun contra => contra (input2169 v raw2169)), (fun contra => contra (input2171 v raw2171)), (fun contra => contra (input2172 v raw2172)), (fun contra => contra (input2173 v raw2173)), (fun contra => contra (input2174 v raw2174)), (fun contra => contra (input2175 v raw2175)), (fun contra => contra (input2176 v raw2176)), (fun contra => contra (input2180 v raw2180)), (fun contra => contra (input2181 v raw2181)), (fun contra => contra (input2182 v raw2182)), valid18868 v, valid18869 v, valid18873 v, valid18875 v, valid18876 v⟩
  · exact ⟨valid18877 v, valid18878 v, valid18879 v, valid18881 v, valid18883 v, valid18885 v, valid18886 v, valid18887 v, valid18888 v, valid18890 v, valid18891 v, valid18892 v, valid18894 v, valid18895 v, valid18901 v, valid18902 v, valid18908 v, valid18909 v, valid18910 v, valid18912 v, valid18914 v, valid18915 v, valid18916 v, valid18919 v⟩
  · exact ⟨valid18920 v, valid18921 v, valid18922 v, valid18923 v, valid18925 v, valid18926 v, valid18927 v, valid18928 v, valid18930 v, valid18932 v, valid18934 v, valid18936 v, valid18937 v, valid18940 v, valid18941 v, valid18942 v, valid18943 v, valid18944 v, valid18950 v, valid18951 v, valid18952 v, valid18954 v, valid18956 v, valid18958 v⟩
  · exact ⟨valid18962 v, valid18963 v, valid18968 v, valid18969 v, valid18970 v, valid18971 v, valid18972 v, valid18973 v, valid18974 v, valid18975 v, valid18976 v, valid18977 v, valid18978 v, valid18979 v, valid18980 v, valid18981 v, valid18982 v, valid18983 v, valid18984 v, valid18985 v, valid18986 v, valid18987 v, valid18988 v, valid18989 v⟩
  · exact ⟨valid18990 v, valid18992 v, valid18993 v, valid18995 v, valid18996 v, valid18998 v, valid18999 v, valid19000 v, valid19004 v, valid19005 v, valid19007 v, valid19009 v, valid19010 v, valid19011 v, valid19013 v, valid19016 v, valid19019 v, valid19020 v, valid19021 v, valid19030 v, valid19031 v, valid19032 v, valid19038 v, valid19039 v⟩
  · exact ⟨valid19040 v, valid19047 v, valid19048 v, valid19050 v, valid19051 v, valid19053 v, valid19054 v, valid19055 v, valid19056 v, valid19057 v, valid19059 v, valid19060 v, valid19062 v, valid19063 v, valid19064 v, valid19066 v, valid19067 v, valid19072 v, valid19073 v, valid19074 v, valid19078 v, valid19079 v, valid19080 v, valid19081 v⟩
  · exact ⟨valid19083 v, valid19084 v, valid19085 v, valid19086 v, valid19087 v, valid19091 v, valid19094 v, valid19099 v, valid19101 v, valid19102 v, valid19104 v, valid19105 v, valid19106 v, valid19110 v, valid19111 v, valid19112 v, valid19117 v, valid19118 v, valid19119 v, valid19120 v, valid19122 v, valid19123 v, valid19126 v, valid19127 v⟩
  · exact ⟨valid19130 v, valid19131 v, valid19133 v, valid19134 v, valid19135 v, valid19136 v, valid19137 v, valid19138 v, valid19142 v, valid19143 v, valid19145 v, valid19146 v, valid19148 v, valid19153 v, valid19156 v, valid19157 v, valid19161 v, valid19164 v, valid19165 v, valid19168 v, valid19169 v, valid19170 v, valid19172 v, valid19174 v⟩
  · exact ⟨valid19177 v, valid19180 v, valid19182 v, valid19183 v, valid19184 v, valid19187 v, valid19190 v, valid19191 v, valid19192 v, valid19193 v, valid19194 v, valid19195 v, valid19196 v, valid19197 v, valid19202 v, valid19211 v, valid19220 v, valid19222 v, valid19224 v, valid19226 v, valid19233 v, valid19236 v, valid19237 v, valid19238 v⟩
  · exact ⟨valid19239 v, valid19241 v, valid19242 v, valid19243 v, valid19245 v, valid19246 v, valid19253 v, valid19254 v, valid19261 v, valid19263 v, valid19264 v, valid19266 v, valid19267 v, valid19277 v, valid19281 v, valid19284 v, valid19285 v, valid19286 v, valid19287 v, valid19288 v, valid19289 v, valid19290 v, valid19292 v, valid19295 v⟩
  · exact ⟨valid19300 v, valid19301 v, valid19302 v, valid19303 v, valid19306 v, valid19307 v, valid19308 v, valid19309 v, valid19311 v, valid19312 v, valid19313 v, valid19319 v, valid19320 v, valid19328 v, valid19329 v, valid19332 v, valid19341 v, valid19348 v, valid19360 v, valid19362 v, valid19366 v, valid19368 v, valid19369 v, valid19370 v⟩
  · exact ⟨valid19371 v, valid19372 v, valid19378 v, valid19380 v, valid19395 v, valid19399 v, valid19401 v, valid19403 v, valid19416 v, valid19427 v, valid19429 v, valid19430 v, valid19433 v, valid19438 v, valid19439 v, valid19441 v, valid19442 v, valid19443 v, valid19451 v, valid19455 v, valid19461 v, valid19462 v, valid19464 v, valid19475 v⟩
  · exact ⟨valid19478 v, valid19502 v, valid19505 v, valid19506 v, valid19507 v, valid19511 v, valid19513 v, valid19514 v, valid19522 v, valid19544 v, valid19547 v, valid19550 v, valid19555 v, valid19558 v, valid19561 v, valid19565 v, valid19580 v, valid19583 v, valid19587 v, valid19588 v, valid19592 v, valid19593 v, valid19594 v, valid19598 v⟩
  · exact ⟨valid19600 v, valid19601 v, valid19659 v, valid19660 v, valid19662 v, valid19663 v, valid19664 v, valid19668 v, valid19670 v, valid19687 v, valid19692 v, valid19710 v, valid19722 v, valid19723 v, valid19726 v, valid19730 v, valid19735 v, valid19738 v, valid19739 v, valid19765 v, valid19767 v, valid19774 v, valid19806 v, valid19813 v⟩
  · exact ⟨valid19814 v, valid19815 v, valid19816 v, valid19817 v, valid19820 v, valid19821 v, valid19827 v, valid19857 v, valid19859 v, valid19874 v, valid19878 v, valid19904 v, valid19907 v, valid19911 v, valid19912 v, valid19913 v, valid19951 v, valid19988 v, valid19991 v, valid19994 v, valid19997 v, valid19998 v, valid19999 v, valid20000 v⟩
  · exact ⟨valid20001 v, valid20003 v, valid20033 v, valid20039 v, valid20045 v, valid20061 v, valid20075 v, valid20076 v, valid20080 v, valid20083 v, valid20089 v, valid20090 v, valid20156 v, valid20175 v, valid20183 v, valid20185 v, valid20186 v, valid20187 v, valid20206 v, valid20220 v, valid20239 v, valid20268 v, valid20271 v, valid20273 v⟩
  · exact ⟨valid20277 v, valid20278 v, valid20308 v, valid20326 v, valid20361 v, valid20368 v, valid20391 v, valid20419 v, valid20422 v, valid20426 v, valid20435 v, valid20441 v, valid20442 v, valid20443 v, valid20457 v, valid20468 v, valid20469 v, valid20470 v, valid21544 v, valid21560 v, valid21576 v, valid21662 v, valid21675 v, valid21712 v⟩
  · exact ⟨valid21776 v, valid21797 v, valid21868 v, valid22216 v, valid22241 v⟩
#print axioms no_selected_inputs
end E827Hard.M34352390144
