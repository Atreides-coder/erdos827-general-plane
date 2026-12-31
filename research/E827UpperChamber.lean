import E827UpperChamberSAT
import E827UpperLinearBranches

/-! Soundness of all 510 propositional clauses for the residual sign chamber.
The vertex numbers use lexicographically ordered triples with repetitions.
The options on each five-set consist of one equality and the six forced
comparisons at the other apexes. The theorem rules out this finite real model. -/
namespace E827Upper.Chamber34293612544

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option linter.unusedVariables false
abbrev EdgeWeights := Fin 7 → Fin 7 → ℝ

def nodeScore (w : EdgeWeights) : Nat → ℝ
  | 0 => edgeScore w 0 0 0
  | 1 => edgeScore w 0 0 1
  | 2 => edgeScore w 0 0 2
  | 3 => edgeScore w 0 0 3
  | 4 => edgeScore w 0 0 4
  | 5 => edgeScore w 0 0 5
  | 6 => edgeScore w 0 0 6
  | 7 => edgeScore w 0 1 1
  | 8 => edgeScore w 0 1 2
  | 9 => edgeScore w 0 1 3
  | 10 => edgeScore w 0 1 4
  | 11 => edgeScore w 0 1 5
  | 12 => edgeScore w 0 1 6
  | 13 => edgeScore w 0 2 2
  | 14 => edgeScore w 0 2 3
  | 15 => edgeScore w 0 2 4
  | 16 => edgeScore w 0 2 5
  | 17 => edgeScore w 0 2 6
  | 18 => edgeScore w 0 3 3
  | 19 => edgeScore w 0 3 4
  | 20 => edgeScore w 0 3 5
  | 21 => edgeScore w 0 3 6
  | 22 => edgeScore w 0 4 4
  | 23 => edgeScore w 0 4 5
  | 24 => edgeScore w 0 4 6
  | 25 => edgeScore w 0 5 5
  | 26 => edgeScore w 0 5 6
  | 27 => edgeScore w 0 6 6
  | 28 => edgeScore w 1 1 1
  | 29 => edgeScore w 1 1 2
  | 30 => edgeScore w 1 1 3
  | 31 => edgeScore w 1 1 4
  | 32 => edgeScore w 1 1 5
  | 33 => edgeScore w 1 1 6
  | 34 => edgeScore w 1 2 2
  | 35 => edgeScore w 1 2 3
  | 36 => edgeScore w 1 2 4
  | 37 => edgeScore w 1 2 5
  | 38 => edgeScore w 1 2 6
  | 39 => edgeScore w 1 3 3
  | 40 => edgeScore w 1 3 4
  | 41 => edgeScore w 1 3 5
  | 42 => edgeScore w 1 3 6
  | 43 => edgeScore w 1 4 4
  | 44 => edgeScore w 1 4 5
  | 45 => edgeScore w 1 4 6
  | 46 => edgeScore w 1 5 5
  | 47 => edgeScore w 1 5 6
  | 48 => edgeScore w 1 6 6
  | 49 => edgeScore w 2 2 2
  | 50 => edgeScore w 2 2 3
  | 51 => edgeScore w 2 2 4
  | 52 => edgeScore w 2 2 5
  | 53 => edgeScore w 2 2 6
  | 54 => edgeScore w 2 3 3
  | 55 => edgeScore w 2 3 4
  | 56 => edgeScore w 2 3 5
  | 57 => edgeScore w 2 3 6
  | 58 => edgeScore w 2 4 4
  | 59 => edgeScore w 2 4 5
  | 60 => edgeScore w 2 4 6
  | 61 => edgeScore w 2 5 5
  | 62 => edgeScore w 2 5 6
  | 63 => edgeScore w 2 6 6
  | 64 => edgeScore w 3 3 3
  | 65 => edgeScore w 3 3 4
  | 66 => edgeScore w 3 3 5
  | 67 => edgeScore w 3 3 6
  | 68 => edgeScore w 3 4 4
  | 69 => edgeScore w 3 4 5
  | 70 => edgeScore w 3 4 6
  | 71 => edgeScore w 3 5 5
  | 72 => edgeScore w 3 5 6
  | 73 => edgeScore w 3 6 6
  | 74 => edgeScore w 4 4 4
  | 75 => edgeScore w 4 4 5
  | 76 => edgeScore w 4 4 6
  | 77 => edgeScore w 4 5 5
  | 78 => edgeScore w 4 5 6
  | 79 => edgeScore w 4 6 6
  | 80 => edgeScore w 5 5 5
  | 81 => edgeScore w 5 5 6
  | 82 => edgeScore w 5 6 6
  | 83 => edgeScore w 6 6 6
  | _ => 0

def BaseFact (w : EdgeWeights) : Nat → Prop
  | 0 => nodeScore w 1 < nodeScore w 0
  | 1 => nodeScore w 2 < nodeScore w 0
  | 2 => nodeScore w 3 < nodeScore w 0
  | 3 => nodeScore w 4 < nodeScore w 0
  | 4 => nodeScore w 5 < nodeScore w 0
  | 5 => nodeScore w 6 < nodeScore w 0
  | 6 => nodeScore w 2 < nodeScore w 1
  | 7 => nodeScore w 3 < nodeScore w 1
  | 8 => nodeScore w 4 < nodeScore w 1
  | 9 => nodeScore w 5 < nodeScore w 1
  | 10 => nodeScore w 6 < nodeScore w 1
  | 11 => nodeScore w 3 < nodeScore w 2
  | 12 => nodeScore w 4 < nodeScore w 2
  | 13 => nodeScore w 5 < nodeScore w 2
  | 14 => nodeScore w 6 < nodeScore w 2
  | 15 => nodeScore w 4 < nodeScore w 3
  | 16 => nodeScore w 5 < nodeScore w 3
  | 17 => nodeScore w 6 < nodeScore w 3
  | 18 => nodeScore w 5 < nodeScore w 4
  | 19 => nodeScore w 6 < nodeScore w 4
  | 20 => nodeScore w 6 < nodeScore w 5
  | 21 => nodeScore w 7 < nodeScore w 1
  | 22 => nodeScore w 8 < nodeScore w 1
  | 23 => nodeScore w 9 < nodeScore w 1
  | 24 => nodeScore w 10 < nodeScore w 1
  | 25 => nodeScore w 11 < nodeScore w 1
  | 26 => nodeScore w 12 < nodeScore w 1
  | 27 => nodeScore w 8 < nodeScore w 7
  | 28 => nodeScore w 9 < nodeScore w 7
  | 29 => nodeScore w 10 < nodeScore w 7
  | 30 => nodeScore w 11 < nodeScore w 7
  | 31 => nodeScore w 12 < nodeScore w 7
  | 32 => nodeScore w 9 < nodeScore w 8
  | 33 => nodeScore w 10 < nodeScore w 8
  | 34 => nodeScore w 11 < nodeScore w 8
  | 35 => nodeScore w 12 < nodeScore w 8
  | 36 => nodeScore w 10 < nodeScore w 9
  | 37 => nodeScore w 11 < nodeScore w 9
  | 38 => nodeScore w 12 < nodeScore w 9
  | 39 => nodeScore w 11 < nodeScore w 10
  | 40 => nodeScore w 12 < nodeScore w 10
  | 41 => nodeScore w 12 < nodeScore w 11
  | 42 => nodeScore w 8 < nodeScore w 2
  | 43 => nodeScore w 13 < nodeScore w 2
  | 44 => nodeScore w 14 < nodeScore w 2
  | 45 => nodeScore w 15 < nodeScore w 2
  | 46 => nodeScore w 16 < nodeScore w 2
  | 47 => nodeScore w 17 < nodeScore w 2
  | 48 => nodeScore w 13 < nodeScore w 8
  | 49 => nodeScore w 14 < nodeScore w 8
  | 50 => nodeScore w 15 < nodeScore w 8
  | 51 => nodeScore w 16 < nodeScore w 8
  | 52 => nodeScore w 17 < nodeScore w 8
  | 53 => nodeScore w 14 < nodeScore w 13
  | 54 => nodeScore w 15 < nodeScore w 13
  | 55 => nodeScore w 16 < nodeScore w 13
  | 56 => nodeScore w 17 < nodeScore w 13
  | 57 => nodeScore w 15 < nodeScore w 14
  | 58 => nodeScore w 16 < nodeScore w 14
  | 59 => nodeScore w 17 < nodeScore w 14
  | 60 => nodeScore w 16 < nodeScore w 15
  | 61 => nodeScore w 17 < nodeScore w 15
  | 62 => nodeScore w 17 < nodeScore w 16
  | 63 => nodeScore w 9 < nodeScore w 3
  | 64 => nodeScore w 14 < nodeScore w 3
  | 65 => nodeScore w 18 < nodeScore w 3
  | 66 => nodeScore w 19 < nodeScore w 3
  | 67 => nodeScore w 20 < nodeScore w 3
  | 68 => nodeScore w 21 < nodeScore w 3
  | 69 => nodeScore w 14 < nodeScore w 9
  | 70 => nodeScore w 18 < nodeScore w 9
  | 71 => nodeScore w 19 < nodeScore w 9
  | 72 => nodeScore w 20 < nodeScore w 9
  | 73 => nodeScore w 21 < nodeScore w 9
  | 74 => nodeScore w 18 < nodeScore w 14
  | 75 => nodeScore w 19 < nodeScore w 14
  | 76 => nodeScore w 20 < nodeScore w 14
  | 77 => nodeScore w 21 < nodeScore w 14
  | 78 => nodeScore w 19 < nodeScore w 20
  | 79 => nodeScore w 19 < nodeScore w 21
  | 80 => nodeScore w 20 < nodeScore w 21
  | 81 => nodeScore w 10 < nodeScore w 4
  | 82 => nodeScore w 15 < nodeScore w 4
  | 83 => nodeScore w 19 < nodeScore w 4
  | 84 => nodeScore w 22 < nodeScore w 4
  | 85 => nodeScore w 23 < nodeScore w 4
  | 86 => nodeScore w 24 < nodeScore w 4
  | 87 => nodeScore w 15 < nodeScore w 10
  | 88 => nodeScore w 19 < nodeScore w 10
  | 89 => nodeScore w 22 < nodeScore w 10
  | 90 => nodeScore w 23 < nodeScore w 10
  | 91 => nodeScore w 24 < nodeScore w 10
  | 92 => nodeScore w 19 < nodeScore w 15
  | 93 => nodeScore w 22 < nodeScore w 15
  | 94 => nodeScore w 23 < nodeScore w 15
  | 95 => nodeScore w 24 < nodeScore w 15
  | 96 => nodeScore w 19 < nodeScore w 23
  | 97 => nodeScore w 19 < nodeScore w 24
  | 98 => nodeScore w 22 < nodeScore w 23
  | 99 => nodeScore w 22 < nodeScore w 24
  | 100 => nodeScore w 23 < nodeScore w 24
  | 101 => nodeScore w 11 < nodeScore w 5
  | 102 => nodeScore w 16 < nodeScore w 5
  | 103 => nodeScore w 20 < nodeScore w 5
  | 104 => nodeScore w 23 < nodeScore w 5
  | 105 => nodeScore w 25 < nodeScore w 5
  | 106 => nodeScore w 26 < nodeScore w 5
  | 107 => nodeScore w 16 < nodeScore w 11
  | 108 => nodeScore w 20 < nodeScore w 11
  | 109 => nodeScore w 23 < nodeScore w 11
  | 110 => nodeScore w 25 < nodeScore w 11
  | 111 => nodeScore w 26 < nodeScore w 11
  | 112 => nodeScore w 20 < nodeScore w 16
  | 113 => nodeScore w 23 < nodeScore w 16
  | 114 => nodeScore w 25 < nodeScore w 16
  | 115 => nodeScore w 26 < nodeScore w 16
  | 116 => nodeScore w 20 < nodeScore w 23
  | 117 => nodeScore w 20 < nodeScore w 25
  | 118 => nodeScore w 20 < nodeScore w 26
  | 119 => nodeScore w 23 < nodeScore w 25
  | 120 => nodeScore w 23 < nodeScore w 26
  | 121 => nodeScore w 25 < nodeScore w 26
  | 122 => nodeScore w 12 < nodeScore w 6
  | 123 => nodeScore w 17 < nodeScore w 6
  | 124 => nodeScore w 21 < nodeScore w 6
  | 125 => nodeScore w 24 < nodeScore w 6
  | 126 => nodeScore w 26 < nodeScore w 6
  | 127 => nodeScore w 17 < nodeScore w 12
  | 128 => nodeScore w 21 < nodeScore w 12
  | 129 => nodeScore w 24 < nodeScore w 12
  | 130 => nodeScore w 26 < nodeScore w 12
  | 131 => nodeScore w 21 < nodeScore w 17
  | 132 => nodeScore w 24 < nodeScore w 17
  | 133 => nodeScore w 26 < nodeScore w 17
  | 134 => nodeScore w 21 < nodeScore w 24
  | 135 => nodeScore w 21 < nodeScore w 26
  | 136 => nodeScore w 21 < nodeScore w 27
  | 137 => nodeScore w 24 < nodeScore w 26
  | 138 => nodeScore w 24 < nodeScore w 27
  | 139 => nodeScore w 26 < nodeScore w 27
  | 140 => nodeScore w 28 < nodeScore w 7
  | 141 => nodeScore w 29 < nodeScore w 7
  | 142 => nodeScore w 30 < nodeScore w 7
  | 143 => nodeScore w 31 < nodeScore w 7
  | 144 => nodeScore w 32 < nodeScore w 7
  | 145 => nodeScore w 33 < nodeScore w 7
  | 146 => nodeScore w 29 < nodeScore w 28
  | 147 => nodeScore w 30 < nodeScore w 28
  | 148 => nodeScore w 31 < nodeScore w 28
  | 149 => nodeScore w 32 < nodeScore w 28
  | 150 => nodeScore w 33 < nodeScore w 28
  | 151 => nodeScore w 30 < nodeScore w 29
  | 152 => nodeScore w 31 < nodeScore w 29
  | 153 => nodeScore w 32 < nodeScore w 29
  | 154 => nodeScore w 33 < nodeScore w 29
  | 155 => nodeScore w 31 < nodeScore w 30
  | 156 => nodeScore w 32 < nodeScore w 30
  | 157 => nodeScore w 33 < nodeScore w 30
  | 158 => nodeScore w 32 < nodeScore w 31
  | 159 => nodeScore w 33 < nodeScore w 31
  | 160 => nodeScore w 33 < nodeScore w 32
  | 161 => nodeScore w 29 < nodeScore w 8
  | 162 => nodeScore w 34 < nodeScore w 8
  | 163 => nodeScore w 35 < nodeScore w 8
  | 164 => nodeScore w 36 < nodeScore w 8
  | 165 => nodeScore w 37 < nodeScore w 8
  | 166 => nodeScore w 38 < nodeScore w 8
  | 167 => nodeScore w 34 < nodeScore w 29
  | 168 => nodeScore w 35 < nodeScore w 29
  | 169 => nodeScore w 36 < nodeScore w 29
  | 170 => nodeScore w 37 < nodeScore w 29
  | 171 => nodeScore w 38 < nodeScore w 29
  | 172 => nodeScore w 35 < nodeScore w 34
  | 173 => nodeScore w 36 < nodeScore w 34
  | 174 => nodeScore w 37 < nodeScore w 34
  | 175 => nodeScore w 38 < nodeScore w 34
  | 176 => nodeScore w 36 < nodeScore w 35
  | 177 => nodeScore w 37 < nodeScore w 35
  | 178 => nodeScore w 38 < nodeScore w 35
  | 179 => nodeScore w 37 < nodeScore w 36
  | 180 => nodeScore w 38 < nodeScore w 36
  | 181 => nodeScore w 38 < nodeScore w 37
  | 182 => nodeScore w 30 < nodeScore w 9
  | 183 => nodeScore w 35 < nodeScore w 9
  | 184 => nodeScore w 39 < nodeScore w 9
  | 185 => nodeScore w 40 < nodeScore w 9
  | 186 => nodeScore w 41 < nodeScore w 9
  | 187 => nodeScore w 42 < nodeScore w 9
  | 188 => nodeScore w 35 < nodeScore w 30
  | 189 => nodeScore w 39 < nodeScore w 30
  | 190 => nodeScore w 40 < nodeScore w 30
  | 191 => nodeScore w 41 < nodeScore w 30
  | 192 => nodeScore w 42 < nodeScore w 30
  | 193 => nodeScore w 39 < nodeScore w 35
  | 194 => nodeScore w 40 < nodeScore w 35
  | 195 => nodeScore w 41 < nodeScore w 35
  | 196 => nodeScore w 42 < nodeScore w 35
  | 197 => nodeScore w 40 < nodeScore w 41
  | 198 => nodeScore w 40 < nodeScore w 42
  | 199 => nodeScore w 41 < nodeScore w 42
  | 200 => nodeScore w 31 < nodeScore w 10
  | 201 => nodeScore w 36 < nodeScore w 10
  | 202 => nodeScore w 40 < nodeScore w 10
  | 203 => nodeScore w 43 < nodeScore w 10
  | 204 => nodeScore w 44 < nodeScore w 10
  | 205 => nodeScore w 45 < nodeScore w 10
  | 206 => nodeScore w 36 < nodeScore w 31
  | 207 => nodeScore w 40 < nodeScore w 31
  | 208 => nodeScore w 43 < nodeScore w 31
  | 209 => nodeScore w 44 < nodeScore w 31
  | 210 => nodeScore w 45 < nodeScore w 31
  | 211 => nodeScore w 40 < nodeScore w 36
  | 212 => nodeScore w 43 < nodeScore w 36
  | 213 => nodeScore w 44 < nodeScore w 36
  | 214 => nodeScore w 45 < nodeScore w 36
  | 215 => nodeScore w 40 < nodeScore w 44
  | 216 => nodeScore w 40 < nodeScore w 45
  | 217 => nodeScore w 43 < nodeScore w 44
  | 218 => nodeScore w 43 < nodeScore w 45
  | 219 => nodeScore w 44 < nodeScore w 45
  | 220 => nodeScore w 32 < nodeScore w 11
  | 221 => nodeScore w 37 < nodeScore w 11
  | 222 => nodeScore w 41 < nodeScore w 11
  | 223 => nodeScore w 44 < nodeScore w 11
  | 224 => nodeScore w 46 < nodeScore w 11
  | 225 => nodeScore w 47 < nodeScore w 11
  | 226 => nodeScore w 37 < nodeScore w 32
  | 227 => nodeScore w 41 < nodeScore w 32
  | 228 => nodeScore w 44 < nodeScore w 32
  | 229 => nodeScore w 46 < nodeScore w 32
  | 230 => nodeScore w 47 < nodeScore w 32
  | 231 => nodeScore w 41 < nodeScore w 37
  | 232 => nodeScore w 44 < nodeScore w 37
  | 233 => nodeScore w 46 < nodeScore w 37
  | 234 => nodeScore w 47 < nodeScore w 37
  | 235 => nodeScore w 41 < nodeScore w 44
  | 236 => nodeScore w 41 < nodeScore w 46
  | 237 => nodeScore w 41 < nodeScore w 47
  | 238 => nodeScore w 44 < nodeScore w 46
  | 239 => nodeScore w 44 < nodeScore w 47
  | 240 => nodeScore w 46 < nodeScore w 47
  | 241 => nodeScore w 33 < nodeScore w 12
  | 242 => nodeScore w 38 < nodeScore w 12
  | 243 => nodeScore w 42 < nodeScore w 12
  | 244 => nodeScore w 45 < nodeScore w 12
  | 245 => nodeScore w 47 < nodeScore w 12
  | 246 => nodeScore w 38 < nodeScore w 33
  | 247 => nodeScore w 42 < nodeScore w 33
  | 248 => nodeScore w 45 < nodeScore w 33
  | 249 => nodeScore w 47 < nodeScore w 33
  | 250 => nodeScore w 42 < nodeScore w 38
  | 251 => nodeScore w 45 < nodeScore w 38
  | 252 => nodeScore w 47 < nodeScore w 38
  | 253 => nodeScore w 42 < nodeScore w 45
  | 254 => nodeScore w 42 < nodeScore w 47
  | 255 => nodeScore w 42 < nodeScore w 48
  | 256 => nodeScore w 45 < nodeScore w 47
  | 257 => nodeScore w 45 < nodeScore w 48
  | 258 => nodeScore w 47 < nodeScore w 48
  | 259 => nodeScore w 34 < nodeScore w 13
  | 260 => nodeScore w 49 < nodeScore w 13
  | 261 => nodeScore w 50 < nodeScore w 13
  | 262 => nodeScore w 51 < nodeScore w 13
  | 263 => nodeScore w 52 < nodeScore w 13
  | 264 => nodeScore w 53 < nodeScore w 13
  | 265 => nodeScore w 49 < nodeScore w 34
  | 266 => nodeScore w 50 < nodeScore w 34
  | 267 => nodeScore w 51 < nodeScore w 34
  | 268 => nodeScore w 52 < nodeScore w 34
  | 269 => nodeScore w 53 < nodeScore w 34
  | 270 => nodeScore w 35 < nodeScore w 14
  | 271 => nodeScore w 50 < nodeScore w 14
  | 272 => nodeScore w 54 < nodeScore w 14
  | 273 => nodeScore w 55 < nodeScore w 14
  | 274 => nodeScore w 56 < nodeScore w 14
  | 275 => nodeScore w 57 < nodeScore w 14
  | 276 => nodeScore w 50 < nodeScore w 35
  | 277 => nodeScore w 54 < nodeScore w 35
  | 278 => nodeScore w 55 < nodeScore w 35
  | 279 => nodeScore w 56 < nodeScore w 35
  | 280 => nodeScore w 57 < nodeScore w 35
  | 281 => nodeScore w 55 < nodeScore w 56
  | 282 => nodeScore w 55 < nodeScore w 57
  | 283 => nodeScore w 56 < nodeScore w 57
  | 284 => nodeScore w 36 < nodeScore w 15
  | 285 => nodeScore w 51 < nodeScore w 15
  | 286 => nodeScore w 55 < nodeScore w 15
  | 287 => nodeScore w 58 < nodeScore w 15
  | 288 => nodeScore w 59 < nodeScore w 15
  | 289 => nodeScore w 60 < nodeScore w 15
  | 290 => nodeScore w 51 < nodeScore w 36
  | 291 => nodeScore w 55 < nodeScore w 36
  | 292 => nodeScore w 58 < nodeScore w 36
  | 293 => nodeScore w 59 < nodeScore w 36
  | 294 => nodeScore w 60 < nodeScore w 36
  | 295 => nodeScore w 55 < nodeScore w 59
  | 296 => nodeScore w 55 < nodeScore w 60
  | 297 => nodeScore w 58 < nodeScore w 59
  | 298 => nodeScore w 58 < nodeScore w 60
  | 299 => nodeScore w 59 < nodeScore w 60
  | 300 => nodeScore w 37 < nodeScore w 16
  | 301 => nodeScore w 52 < nodeScore w 16
  | 302 => nodeScore w 56 < nodeScore w 16
  | 303 => nodeScore w 59 < nodeScore w 16
  | 304 => nodeScore w 61 < nodeScore w 16
  | 305 => nodeScore w 62 < nodeScore w 16
  | 306 => nodeScore w 52 < nodeScore w 37
  | 307 => nodeScore w 56 < nodeScore w 37
  | 308 => nodeScore w 59 < nodeScore w 37
  | 309 => nodeScore w 61 < nodeScore w 37
  | 310 => nodeScore w 62 < nodeScore w 37
  | 311 => nodeScore w 56 < nodeScore w 59
  | 312 => nodeScore w 56 < nodeScore w 61
  | 313 => nodeScore w 56 < nodeScore w 62
  | 314 => nodeScore w 59 < nodeScore w 61
  | 315 => nodeScore w 59 < nodeScore w 62
  | 316 => nodeScore w 61 < nodeScore w 62
  | 317 => nodeScore w 38 < nodeScore w 17
  | 318 => nodeScore w 53 < nodeScore w 17
  | 319 => nodeScore w 57 < nodeScore w 17
  | 320 => nodeScore w 60 < nodeScore w 17
  | 321 => nodeScore w 62 < nodeScore w 17
  | 322 => nodeScore w 53 < nodeScore w 38
  | 323 => nodeScore w 57 < nodeScore w 38
  | 324 => nodeScore w 60 < nodeScore w 38
  | 325 => nodeScore w 62 < nodeScore w 38
  | 326 => nodeScore w 57 < nodeScore w 60
  | 327 => nodeScore w 57 < nodeScore w 62
  | 328 => nodeScore w 57 < nodeScore w 63
  | 329 => nodeScore w 60 < nodeScore w 62
  | 330 => nodeScore w 60 < nodeScore w 63
  | 331 => nodeScore w 62 < nodeScore w 63
  | 332 => nodeScore w 39 < nodeScore w 18
  | 333 => nodeScore w 54 < nodeScore w 18
  | 334 => nodeScore w 54 < nodeScore w 39
  | 335 => nodeScore w 65 < nodeScore w 66
  | 336 => nodeScore w 65 < nodeScore w 67
  | 337 => nodeScore w 66 < nodeScore w 67
  | 338 => nodeScore w 40 < nodeScore w 19
  | 339 => nodeScore w 55 < nodeScore w 19
  | 340 => nodeScore w 19 < nodeScore w 69
  | 341 => nodeScore w 19 < nodeScore w 70
  | 342 => nodeScore w 55 < nodeScore w 40
  | 343 => nodeScore w 40 < nodeScore w 69
  | 344 => nodeScore w 40 < nodeScore w 70
  | 345 => nodeScore w 55 < nodeScore w 69
  | 346 => nodeScore w 55 < nodeScore w 70
  | 347 => nodeScore w 65 < nodeScore w 69
  | 348 => nodeScore w 65 < nodeScore w 70
  | 349 => nodeScore w 68 < nodeScore w 69
  | 350 => nodeScore w 68 < nodeScore w 70
  | 351 => nodeScore w 69 < nodeScore w 70
  | 352 => nodeScore w 41 < nodeScore w 20
  | 353 => nodeScore w 56 < nodeScore w 20
  | 354 => nodeScore w 20 < nodeScore w 69
  | 355 => nodeScore w 20 < nodeScore w 71
  | 356 => nodeScore w 20 < nodeScore w 72
  | 357 => nodeScore w 56 < nodeScore w 41
  | 358 => nodeScore w 41 < nodeScore w 69
  | 359 => nodeScore w 41 < nodeScore w 71
  | 360 => nodeScore w 41 < nodeScore w 72
  | 361 => nodeScore w 56 < nodeScore w 69
  | 362 => nodeScore w 56 < nodeScore w 71
  | 363 => nodeScore w 56 < nodeScore w 72
  | 364 => nodeScore w 66 < nodeScore w 69
  | 365 => nodeScore w 66 < nodeScore w 71
  | 366 => nodeScore w 66 < nodeScore w 72
  | 367 => nodeScore w 69 < nodeScore w 71
  | 368 => nodeScore w 69 < nodeScore w 72
  | 369 => nodeScore w 71 < nodeScore w 72
  | 370 => nodeScore w 42 < nodeScore w 21
  | 371 => nodeScore w 57 < nodeScore w 21
  | 372 => nodeScore w 21 < nodeScore w 70
  | 373 => nodeScore w 21 < nodeScore w 72
  | 374 => nodeScore w 21 < nodeScore w 73
  | 375 => nodeScore w 57 < nodeScore w 42
  | 376 => nodeScore w 42 < nodeScore w 70
  | 377 => nodeScore w 42 < nodeScore w 72
  | 378 => nodeScore w 42 < nodeScore w 73
  | 379 => nodeScore w 57 < nodeScore w 70
  | 380 => nodeScore w 57 < nodeScore w 72
  | 381 => nodeScore w 57 < nodeScore w 73
  | 382 => nodeScore w 67 < nodeScore w 70
  | 383 => nodeScore w 67 < nodeScore w 72
  | 384 => nodeScore w 67 < nodeScore w 73
  | 385 => nodeScore w 70 < nodeScore w 72
  | 386 => nodeScore w 70 < nodeScore w 73
  | 387 => nodeScore w 72 < nodeScore w 73
  | 388 => nodeScore w 43 < nodeScore w 22
  | 389 => nodeScore w 58 < nodeScore w 22
  | 390 => nodeScore w 22 < nodeScore w 75
  | 391 => nodeScore w 22 < nodeScore w 76
  | 392 => nodeScore w 58 < nodeScore w 43
  | 393 => nodeScore w 43 < nodeScore w 75
  | 394 => nodeScore w 43 < nodeScore w 76
  | 395 => nodeScore w 58 < nodeScore w 75
  | 396 => nodeScore w 58 < nodeScore w 76
  | 397 => nodeScore w 68 < nodeScore w 75
  | 398 => nodeScore w 68 < nodeScore w 76
  | 399 => nodeScore w 74 < nodeScore w 75
  | 400 => nodeScore w 74 < nodeScore w 76
  | 401 => nodeScore w 75 < nodeScore w 76
  | 402 => nodeScore w 44 < nodeScore w 23
  | 403 => nodeScore w 59 < nodeScore w 23
  | 404 => nodeScore w 23 < nodeScore w 69
  | 405 => nodeScore w 23 < nodeScore w 75
  | 406 => nodeScore w 23 < nodeScore w 77
  | 407 => nodeScore w 23 < nodeScore w 78
  | 408 => nodeScore w 59 < nodeScore w 44
  | 409 => nodeScore w 44 < nodeScore w 69
  | 410 => nodeScore w 44 < nodeScore w 75
  | 411 => nodeScore w 44 < nodeScore w 77
  | 412 => nodeScore w 44 < nodeScore w 78
  | 413 => nodeScore w 59 < nodeScore w 69
  | 414 => nodeScore w 59 < nodeScore w 75
  | 415 => nodeScore w 59 < nodeScore w 77
  | 416 => nodeScore w 59 < nodeScore w 78
  | 417 => nodeScore w 69 < nodeScore w 75
  | 418 => nodeScore w 69 < nodeScore w 77
  | 419 => nodeScore w 69 < nodeScore w 78
  | 420 => nodeScore w 75 < nodeScore w 77
  | 421 => nodeScore w 75 < nodeScore w 78
  | 422 => nodeScore w 77 < nodeScore w 78
  | 423 => nodeScore w 45 < nodeScore w 24
  | 424 => nodeScore w 60 < nodeScore w 24
  | 425 => nodeScore w 24 < nodeScore w 70
  | 426 => nodeScore w 24 < nodeScore w 76
  | 427 => nodeScore w 24 < nodeScore w 78
  | 428 => nodeScore w 24 < nodeScore w 79
  | 429 => nodeScore w 60 < nodeScore w 45
  | 430 => nodeScore w 45 < nodeScore w 70
  | 431 => nodeScore w 45 < nodeScore w 76
  | 432 => nodeScore w 45 < nodeScore w 78
  | 433 => nodeScore w 45 < nodeScore w 79
  | 434 => nodeScore w 60 < nodeScore w 70
  | 435 => nodeScore w 60 < nodeScore w 76
  | 436 => nodeScore w 60 < nodeScore w 78
  | 437 => nodeScore w 60 < nodeScore w 79
  | 438 => nodeScore w 70 < nodeScore w 76
  | 439 => nodeScore w 70 < nodeScore w 78
  | 440 => nodeScore w 70 < nodeScore w 79
  | 441 => nodeScore w 76 < nodeScore w 78
  | 442 => nodeScore w 76 < nodeScore w 79
  | 443 => nodeScore w 78 < nodeScore w 79
  | 444 => nodeScore w 46 < nodeScore w 25
  | 445 => nodeScore w 61 < nodeScore w 25
  | 446 => nodeScore w 25 < nodeScore w 71
  | 447 => nodeScore w 25 < nodeScore w 77
  | 448 => nodeScore w 25 < nodeScore w 80
  | 449 => nodeScore w 25 < nodeScore w 81
  | 450 => nodeScore w 61 < nodeScore w 46
  | 451 => nodeScore w 46 < nodeScore w 71
  | 452 => nodeScore w 46 < nodeScore w 77
  | 453 => nodeScore w 46 < nodeScore w 80
  | 454 => nodeScore w 46 < nodeScore w 81
  | 455 => nodeScore w 61 < nodeScore w 71
  | 456 => nodeScore w 61 < nodeScore w 77
  | 457 => nodeScore w 61 < nodeScore w 80
  | 458 => nodeScore w 61 < nodeScore w 81
  | 459 => nodeScore w 71 < nodeScore w 77
  | 460 => nodeScore w 71 < nodeScore w 80
  | 461 => nodeScore w 71 < nodeScore w 81
  | 462 => nodeScore w 77 < nodeScore w 80
  | 463 => nodeScore w 77 < nodeScore w 81
  | 464 => nodeScore w 80 < nodeScore w 81
  | 465 => nodeScore w 47 < nodeScore w 26
  | 466 => nodeScore w 62 < nodeScore w 26
  | 467 => nodeScore w 26 < nodeScore w 72
  | 468 => nodeScore w 26 < nodeScore w 78
  | 469 => nodeScore w 26 < nodeScore w 81
  | 470 => nodeScore w 26 < nodeScore w 82
  | 471 => nodeScore w 62 < nodeScore w 47
  | 472 => nodeScore w 47 < nodeScore w 72
  | 473 => nodeScore w 47 < nodeScore w 78
  | 474 => nodeScore w 47 < nodeScore w 81
  | 475 => nodeScore w 47 < nodeScore w 82
  | 476 => nodeScore w 62 < nodeScore w 72
  | 477 => nodeScore w 62 < nodeScore w 78
  | 478 => nodeScore w 62 < nodeScore w 81
  | 479 => nodeScore w 62 < nodeScore w 82
  | 480 => nodeScore w 72 < nodeScore w 78
  | 481 => nodeScore w 72 < nodeScore w 81
  | 482 => nodeScore w 72 < nodeScore w 82
  | 483 => nodeScore w 78 < nodeScore w 81
  | 484 => nodeScore w 78 < nodeScore w 82
  | 485 => nodeScore w 81 < nodeScore w 82
  | 486 => nodeScore w 27 < nodeScore w 73
  | 487 => nodeScore w 27 < nodeScore w 79
  | 488 => nodeScore w 27 < nodeScore w 82
  | 489 => nodeScore w 27 < nodeScore w 83
  | 490 => nodeScore w 48 < nodeScore w 73
  | 491 => nodeScore w 48 < nodeScore w 79
  | 492 => nodeScore w 48 < nodeScore w 82
  | 493 => nodeScore w 48 < nodeScore w 83
  | 494 => nodeScore w 63 < nodeScore w 73
  | 495 => nodeScore w 63 < nodeScore w 79
  | 496 => nodeScore w 63 < nodeScore w 82
  | 497 => nodeScore w 63 < nodeScore w 83
  | 498 => nodeScore w 73 < nodeScore w 79
  | 499 => nodeScore w 73 < nodeScore w 82
  | 500 => nodeScore w 73 < nodeScore w 83
  | 501 => nodeScore w 79 < nodeScore w 82
  | 502 => nodeScore w 79 < nodeScore w 83
  | 503 => nodeScore w 82 < nodeScore w 83
  | _ => True

def HasBase (w : EdgeWeights) : Prop := ∀ i, BaseFact w i

def OptionHolds (w : EdgeWeights) : Nat → Prop
  | 0 => nodeScore w 10 = nodeScore w 14 ∧ nodeScore w 35 < nodeScore w 31 ∧ nodeScore w 50 < nodeScore w 36 ∧ nodeScore w 54 < nodeScore w 40 ∧ nodeScore w 55 < nodeScore w 43 ∧ nodeScore w 56 < nodeScore w 44 ∧ nodeScore w 57 < nodeScore w 45
  | 1 => nodeScore w 10 = nodeScore w 35 ∧ nodeScore w 4 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 15 ∧ nodeScore w 54 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 22 ∧ nodeScore w 56 < nodeScore w 23 ∧ nodeScore w 57 < nodeScore w 24
  | 2 => nodeScore w 15 = nodeScore w 35 ∧ nodeScore w 4 < nodeScore w 9 ∧ nodeScore w 10 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 22 ∧ nodeScore w 41 < nodeScore w 23 ∧ nodeScore w 42 < nodeScore w 24
  | 3 => nodeScore w 19 = nodeScore w 35 ∧ nodeScore w 4 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 29 ∧ nodeScore w 15 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 22 ∧ nodeScore w 37 < nodeScore w 23 ∧ nodeScore w 38 < nodeScore w 24
  | 4 => nodeScore w 19 = nodeScore w 36 ∧ nodeScore w 3 < nodeScore w 8 ∧ nodeScore w 9 < nodeScore w 29 ∧ nodeScore w 14 < nodeScore w 34 ∧ nodeScore w 18 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 20 ∧ nodeScore w 38 < nodeScore w 21
  | 5 => nodeScore w 11 = nodeScore w 14 ∧ nodeScore w 35 < nodeScore w 32 ∧ nodeScore w 50 < nodeScore w 37 ∧ nodeScore w 54 < nodeScore w 41 ∧ nodeScore w 55 < nodeScore w 44 ∧ nodeScore w 56 < nodeScore w 46 ∧ nodeScore w 57 < nodeScore w 47
  | 6 => nodeScore w 11 = nodeScore w 35 ∧ nodeScore w 5 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 16 ∧ nodeScore w 54 < nodeScore w 20 ∧ nodeScore w 55 < nodeScore w 23 ∧ nodeScore w 56 < nodeScore w 25 ∧ nodeScore w 57 < nodeScore w 26
  | 7 => nodeScore w 16 = nodeScore w 35 ∧ nodeScore w 5 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 20 ∧ nodeScore w 40 < nodeScore w 23 ∧ nodeScore w 41 < nodeScore w 25 ∧ nodeScore w 42 < nodeScore w 26
  | 8 => nodeScore w 20 = nodeScore w 35 ∧ nodeScore w 5 < nodeScore w 8 ∧ nodeScore w 11 < nodeScore w 29 ∧ nodeScore w 16 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 23 ∧ nodeScore w 37 < nodeScore w 25 ∧ nodeScore w 38 < nodeScore w 26
  | 9 => nodeScore w 20 = nodeScore w 37 ∧ nodeScore w 3 < nodeScore w 8 ∧ nodeScore w 9 < nodeScore w 29 ∧ nodeScore w 14 < nodeScore w 34 ∧ nodeScore w 18 < nodeScore w 35 ∧ nodeScore w 19 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 21
  | 10 => nodeScore w 12 = nodeScore w 14 ∧ nodeScore w 35 < nodeScore w 33 ∧ nodeScore w 50 < nodeScore w 38 ∧ nodeScore w 54 < nodeScore w 42 ∧ nodeScore w 55 < nodeScore w 45 ∧ nodeScore w 56 < nodeScore w 47 ∧ nodeScore w 57 < nodeScore w 48
  | 11 => nodeScore w 12 = nodeScore w 35 ∧ nodeScore w 6 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 17 ∧ nodeScore w 54 < nodeScore w 21 ∧ nodeScore w 55 < nodeScore w 24 ∧ nodeScore w 56 < nodeScore w 26 ∧ nodeScore w 57 < nodeScore w 27
  | 12 => nodeScore w 17 = nodeScore w 35 ∧ nodeScore w 6 < nodeScore w 9 ∧ nodeScore w 12 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 21 ∧ nodeScore w 40 < nodeScore w 24 ∧ nodeScore w 41 < nodeScore w 26 ∧ nodeScore w 42 < nodeScore w 27
  | 13 => nodeScore w 21 = nodeScore w 35 ∧ nodeScore w 6 < nodeScore w 8 ∧ nodeScore w 12 < nodeScore w 29 ∧ nodeScore w 17 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 24 ∧ nodeScore w 37 < nodeScore w 26 ∧ nodeScore w 38 < nodeScore w 27
  | 14 => nodeScore w 21 = nodeScore w 38 ∧ nodeScore w 3 < nodeScore w 8 ∧ nodeScore w 9 < nodeScore w 29 ∧ nodeScore w 14 < nodeScore w 34 ∧ nodeScore w 18 < nodeScore w 35 ∧ nodeScore w 19 < nodeScore w 36 ∧ nodeScore w 20 < nodeScore w 37
  | 15 => nodeScore w 11 = nodeScore w 15 ∧ nodeScore w 36 < nodeScore w 32 ∧ nodeScore w 51 < nodeScore w 37 ∧ nodeScore w 55 < nodeScore w 41 ∧ nodeScore w 58 < nodeScore w 44 ∧ nodeScore w 59 < nodeScore w 46 ∧ nodeScore w 60 < nodeScore w 47
  | 16 => nodeScore w 11 = nodeScore w 36 ∧ nodeScore w 5 < nodeScore w 15 ∧ nodeScore w 51 < nodeScore w 16 ∧ nodeScore w 55 < nodeScore w 20 ∧ nodeScore w 58 < nodeScore w 23 ∧ nodeScore w 59 < nodeScore w 25 ∧ nodeScore w 60 < nodeScore w 26
  | 17 => nodeScore w 16 = nodeScore w 36 ∧ nodeScore w 5 < nodeScore w 10 ∧ nodeScore w 11 < nodeScore w 31 ∧ nodeScore w 40 < nodeScore w 20 ∧ nodeScore w 43 < nodeScore w 23 ∧ nodeScore w 44 < nodeScore w 25 ∧ nodeScore w 45 < nodeScore w 26
  | 18 => nodeScore w 23 = nodeScore w 36 ∧ nodeScore w 5 < nodeScore w 8 ∧ nodeScore w 11 < nodeScore w 29 ∧ nodeScore w 16 < nodeScore w 34 ∧ nodeScore w 20 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 25 ∧ nodeScore w 38 < nodeScore w 26
  | 19 => nodeScore w 23 = nodeScore w 37 ∧ nodeScore w 4 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 29 ∧ nodeScore w 15 < nodeScore w 34 ∧ nodeScore w 19 < nodeScore w 35 ∧ nodeScore w 22 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 24
  | 20 => nodeScore w 12 = nodeScore w 15 ∧ nodeScore w 36 < nodeScore w 33 ∧ nodeScore w 51 < nodeScore w 38 ∧ nodeScore w 55 < nodeScore w 42 ∧ nodeScore w 58 < nodeScore w 45 ∧ nodeScore w 59 < nodeScore w 47 ∧ nodeScore w 60 < nodeScore w 48
  | 21 => nodeScore w 12 = nodeScore w 36 ∧ nodeScore w 6 < nodeScore w 15 ∧ nodeScore w 51 < nodeScore w 17 ∧ nodeScore w 55 < nodeScore w 21 ∧ nodeScore w 58 < nodeScore w 24 ∧ nodeScore w 59 < nodeScore w 26 ∧ nodeScore w 60 < nodeScore w 27
  | 22 => nodeScore w 17 = nodeScore w 36 ∧ nodeScore w 6 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 31 ∧ nodeScore w 40 < nodeScore w 21 ∧ nodeScore w 43 < nodeScore w 24 ∧ nodeScore w 44 < nodeScore w 26 ∧ nodeScore w 45 < nodeScore w 27
  | 23 => nodeScore w 24 = nodeScore w 36 ∧ nodeScore w 6 < nodeScore w 8 ∧ nodeScore w 12 < nodeScore w 29 ∧ nodeScore w 17 < nodeScore w 34 ∧ nodeScore w 21 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 26 ∧ nodeScore w 38 < nodeScore w 27
  | 24 => nodeScore w 24 = nodeScore w 38 ∧ nodeScore w 4 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 29 ∧ nodeScore w 15 < nodeScore w 34 ∧ nodeScore w 19 < nodeScore w 35 ∧ nodeScore w 22 < nodeScore w 36 ∧ nodeScore w 23 < nodeScore w 37
  | 25 => nodeScore w 12 = nodeScore w 16 ∧ nodeScore w 37 < nodeScore w 33 ∧ nodeScore w 52 < nodeScore w 38 ∧ nodeScore w 56 < nodeScore w 42 ∧ nodeScore w 59 < nodeScore w 45 ∧ nodeScore w 61 < nodeScore w 47 ∧ nodeScore w 62 < nodeScore w 48
  | 26 => nodeScore w 12 = nodeScore w 37 ∧ nodeScore w 6 < nodeScore w 16 ∧ nodeScore w 52 < nodeScore w 17 ∧ nodeScore w 56 < nodeScore w 21 ∧ nodeScore w 59 < nodeScore w 24 ∧ nodeScore w 61 < nodeScore w 26 ∧ nodeScore w 62 < nodeScore w 27
  | 27 => nodeScore w 17 = nodeScore w 37 ∧ nodeScore w 6 < nodeScore w 11 ∧ nodeScore w 12 < nodeScore w 32 ∧ nodeScore w 41 < nodeScore w 21 ∧ nodeScore w 44 < nodeScore w 24 ∧ nodeScore w 46 < nodeScore w 26 ∧ nodeScore w 47 < nodeScore w 27
  | 28 => nodeScore w 26 = nodeScore w 37 ∧ nodeScore w 6 < nodeScore w 8 ∧ nodeScore w 12 < nodeScore w 29 ∧ nodeScore w 17 < nodeScore w 34 ∧ nodeScore w 21 < nodeScore w 35 ∧ nodeScore w 24 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 27
  | 29 => nodeScore w 26 = nodeScore w 38 ∧ nodeScore w 5 < nodeScore w 8 ∧ nodeScore w 11 < nodeScore w 29 ∧ nodeScore w 16 < nodeScore w 34 ∧ nodeScore w 20 < nodeScore w 35 ∧ nodeScore w 23 < nodeScore w 36 ∧ nodeScore w 25 < nodeScore w 37
  | 30 => nodeScore w 9 = nodeScore w 23 ∧ nodeScore w 30 < nodeScore w 44 ∧ nodeScore w 35 < nodeScore w 59 ∧ nodeScore w 39 < nodeScore w 69 ∧ nodeScore w 40 < nodeScore w 75 ∧ nodeScore w 41 < nodeScore w 77 ∧ nodeScore w 42 < nodeScore w 78
  | 31 => nodeScore w 10 = nodeScore w 20 ∧ nodeScore w 31 < nodeScore w 41 ∧ nodeScore w 36 < nodeScore w 56 ∧ nodeScore w 40 < nodeScore w 66 ∧ nodeScore w 43 < nodeScore w 69 ∧ nodeScore w 44 < nodeScore w 71 ∧ nodeScore w 45 < nodeScore w 72
  | 32 => nodeScore w 11 = nodeScore w 19 ∧ nodeScore w 32 < nodeScore w 40 ∧ nodeScore w 37 < nodeScore w 55 ∧ nodeScore w 41 < nodeScore w 65 ∧ nodeScore w 44 < nodeScore w 68 ∧ nodeScore w 46 < nodeScore w 69 ∧ nodeScore w 47 < nodeScore w 70
  | 33 => nodeScore w 11 = nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 32 ∧ nodeScore w 55 < nodeScore w 37 ∧ nodeScore w 65 < nodeScore w 41 ∧ nodeScore w 68 < nodeScore w 44 ∧ nodeScore w 69 < nodeScore w 46 ∧ nodeScore w 70 < nodeScore w 47
  | 34 => nodeScore w 9 = nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 3 ∧ nodeScore w 14 < nodeScore w 59 ∧ nodeScore w 18 < nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 75 ∧ nodeScore w 20 < nodeScore w 77 ∧ nodeScore w 21 < nodeScore w 78
  | 35 => nodeScore w 10 = nodeScore w 41 ∧ nodeScore w 20 < nodeScore w 4 ∧ nodeScore w 15 < nodeScore w 56 ∧ nodeScore w 19 < nodeScore w 66 ∧ nodeScore w 22 < nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 71 ∧ nodeScore w 24 < nodeScore w 72
  | 36 => nodeScore w 11 = nodeScore w 40 ∧ nodeScore w 19 < nodeScore w 5 ∧ nodeScore w 16 < nodeScore w 55 ∧ nodeScore w 20 < nodeScore w 65 ∧ nodeScore w 23 < nodeScore w 68 ∧ nodeScore w 25 < nodeScore w 69 ∧ nodeScore w 26 < nodeScore w 70
  | 37 => nodeScore w 11 = nodeScore w 40 ∧ nodeScore w 5 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 16 ∧ nodeScore w 65 < nodeScore w 20 ∧ nodeScore w 68 < nodeScore w 23 ∧ nodeScore w 69 < nodeScore w 25 ∧ nodeScore w 70 < nodeScore w 26
  | 38 => nodeScore w 9 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 1 ∧ nodeScore w 44 < nodeScore w 7 ∧ nodeScore w 59 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 75 ∧ nodeScore w 11 < nodeScore w 77 ∧ nodeScore w 12 < nodeScore w 78
  | 39 => nodeScore w 19 = nodeScore w 41 ∧ nodeScore w 11 < nodeScore w 4 ∧ nodeScore w 32 < nodeScore w 10 ∧ nodeScore w 37 < nodeScore w 15 ∧ nodeScore w 22 < nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 46 ∧ nodeScore w 24 < nodeScore w 47
  | 40 => nodeScore w 20 = nodeScore w 40 ∧ nodeScore w 10 < nodeScore w 5 ∧ nodeScore w 31 < nodeScore w 11 ∧ nodeScore w 36 < nodeScore w 16 ∧ nodeScore w 23 < nodeScore w 43 ∧ nodeScore w 25 < nodeScore w 44 ∧ nodeScore w 26 < nodeScore w 45
  | 41 => nodeScore w 20 = nodeScore w 40 ∧ nodeScore w 5 < nodeScore w 10 ∧ nodeScore w 11 < nodeScore w 31 ∧ nodeScore w 16 < nodeScore w 36 ∧ nodeScore w 43 < nodeScore w 23 ∧ nodeScore w 44 < nodeScore w 25 ∧ nodeScore w 45 < nodeScore w 26
  | 42 => nodeScore w 10 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 1 ∧ nodeScore w 41 < nodeScore w 7 ∧ nodeScore w 56 < nodeScore w 8 ∧ nodeScore w 66 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 71 ∧ nodeScore w 12 < nodeScore w 72
  | 43 => nodeScore w 19 = nodeScore w 44 ∧ nodeScore w 11 < nodeScore w 3 ∧ nodeScore w 32 < nodeScore w 9 ∧ nodeScore w 37 < nodeScore w 14 ∧ nodeScore w 41 < nodeScore w 18 ∧ nodeScore w 20 < nodeScore w 46 ∧ nodeScore w 21 < nodeScore w 47
  | 44 => nodeScore w 23 = nodeScore w 40 ∧ nodeScore w 9 < nodeScore w 5 ∧ nodeScore w 30 < nodeScore w 11 ∧ nodeScore w 35 < nodeScore w 16 ∧ nodeScore w 39 < nodeScore w 20 ∧ nodeScore w 25 < nodeScore w 41 ∧ nodeScore w 26 < nodeScore w 42
  | 45 => nodeScore w 23 = nodeScore w 40 ∧ nodeScore w 5 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 30 ∧ nodeScore w 16 < nodeScore w 35 ∧ nodeScore w 20 < nodeScore w 39 ∧ nodeScore w 41 < nodeScore w 25 ∧ nodeScore w 42 < nodeScore w 26
  | 46 => nodeScore w 11 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 1 ∧ nodeScore w 40 < nodeScore w 7 ∧ nodeScore w 55 < nodeScore w 8 ∧ nodeScore w 65 < nodeScore w 9 ∧ nodeScore w 68 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 70
  | 47 => nodeScore w 20 = nodeScore w 44 ∧ nodeScore w 10 < nodeScore w 3 ∧ nodeScore w 31 < nodeScore w 9 ∧ nodeScore w 36 < nodeScore w 14 ∧ nodeScore w 40 < nodeScore w 18 ∧ nodeScore w 43 < nodeScore w 19 ∧ nodeScore w 21 < nodeScore w 45
  | 48 => nodeScore w 23 = nodeScore w 41 ∧ nodeScore w 9 < nodeScore w 4 ∧ nodeScore w 30 < nodeScore w 10 ∧ nodeScore w 35 < nodeScore w 15 ∧ nodeScore w 39 < nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 22 ∧ nodeScore w 24 < nodeScore w 42
  | 49 => nodeScore w 23 = nodeScore w 41 ∧ nodeScore w 4 < nodeScore w 9 ∧ nodeScore w 10 < nodeScore w 30 ∧ nodeScore w 15 < nodeScore w 35 ∧ nodeScore w 19 < nodeScore w 39 ∧ nodeScore w 22 < nodeScore w 40 ∧ nodeScore w 42 < nodeScore w 24
  | 50 => nodeScore w 9 = nodeScore w 24 ∧ nodeScore w 30 < nodeScore w 45 ∧ nodeScore w 35 < nodeScore w 60 ∧ nodeScore w 39 < nodeScore w 70 ∧ nodeScore w 40 < nodeScore w 76 ∧ nodeScore w 41 < nodeScore w 78 ∧ nodeScore w 42 < nodeScore w 79
  | 51 => nodeScore w 10 = nodeScore w 21 ∧ nodeScore w 31 < nodeScore w 42 ∧ nodeScore w 36 < nodeScore w 57 ∧ nodeScore w 40 < nodeScore w 67 ∧ nodeScore w 43 < nodeScore w 70 ∧ nodeScore w 44 < nodeScore w 72 ∧ nodeScore w 45 < nodeScore w 73
  | 52 => nodeScore w 12 = nodeScore w 19 ∧ nodeScore w 33 < nodeScore w 40 ∧ nodeScore w 38 < nodeScore w 55 ∧ nodeScore w 42 < nodeScore w 65 ∧ nodeScore w 45 < nodeScore w 68 ∧ nodeScore w 47 < nodeScore w 69 ∧ nodeScore w 48 < nodeScore w 70
  | 53 => nodeScore w 12 = nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 33 ∧ nodeScore w 55 < nodeScore w 38 ∧ nodeScore w 65 < nodeScore w 42 ∧ nodeScore w 68 < nodeScore w 45 ∧ nodeScore w 69 < nodeScore w 47 ∧ nodeScore w 70 < nodeScore w 48
  | 54 => nodeScore w 9 = nodeScore w 45 ∧ nodeScore w 24 < nodeScore w 3 ∧ nodeScore w 14 < nodeScore w 60 ∧ nodeScore w 18 < nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 76 ∧ nodeScore w 20 < nodeScore w 78 ∧ nodeScore w 21 < nodeScore w 79
  | 55 => nodeScore w 10 = nodeScore w 42 ∧ nodeScore w 21 < nodeScore w 4 ∧ nodeScore w 15 < nodeScore w 57 ∧ nodeScore w 19 < nodeScore w 67 ∧ nodeScore w 22 < nodeScore w 70 ∧ nodeScore w 23 < nodeScore w 72 ∧ nodeScore w 24 < nodeScore w 73
  | 56 => nodeScore w 12 = nodeScore w 40 ∧ nodeScore w 19 < nodeScore w 6 ∧ nodeScore w 17 < nodeScore w 55 ∧ nodeScore w 21 < nodeScore w 65 ∧ nodeScore w 24 < nodeScore w 68 ∧ nodeScore w 26 < nodeScore w 69 ∧ nodeScore w 27 < nodeScore w 70
  | 57 => nodeScore w 12 = nodeScore w 40 ∧ nodeScore w 6 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 17 ∧ nodeScore w 65 < nodeScore w 21 ∧ nodeScore w 68 < nodeScore w 24 ∧ nodeScore w 69 < nodeScore w 26 ∧ nodeScore w 70 < nodeScore w 27
  | 58 => nodeScore w 9 = nodeScore w 70 ∧ nodeScore w 24 < nodeScore w 1 ∧ nodeScore w 45 < nodeScore w 7 ∧ nodeScore w 60 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 76 ∧ nodeScore w 11 < nodeScore w 78 ∧ nodeScore w 12 < nodeScore w 79
  | 59 => nodeScore w 19 = nodeScore w 42 ∧ nodeScore w 12 < nodeScore w 4 ∧ nodeScore w 33 < nodeScore w 10 ∧ nodeScore w 38 < nodeScore w 15 ∧ nodeScore w 22 < nodeScore w 45 ∧ nodeScore w 23 < nodeScore w 47 ∧ nodeScore w 24 < nodeScore w 48
  | 60 => nodeScore w 21 = nodeScore w 40 ∧ nodeScore w 10 < nodeScore w 6 ∧ nodeScore w 31 < nodeScore w 12 ∧ nodeScore w 36 < nodeScore w 17 ∧ nodeScore w 24 < nodeScore w 43 ∧ nodeScore w 26 < nodeScore w 44 ∧ nodeScore w 27 < nodeScore w 45
  | 61 => nodeScore w 21 = nodeScore w 40 ∧ nodeScore w 6 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 31 ∧ nodeScore w 17 < nodeScore w 36 ∧ nodeScore w 43 < nodeScore w 24 ∧ nodeScore w 44 < nodeScore w 26 ∧ nodeScore w 45 < nodeScore w 27
  | 62 => nodeScore w 10 = nodeScore w 70 ∧ nodeScore w 21 < nodeScore w 1 ∧ nodeScore w 42 < nodeScore w 7 ∧ nodeScore w 57 < nodeScore w 8 ∧ nodeScore w 67 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 72 ∧ nodeScore w 12 < nodeScore w 73
  | 63 => nodeScore w 19 = nodeScore w 45 ∧ nodeScore w 12 < nodeScore w 3 ∧ nodeScore w 33 < nodeScore w 9 ∧ nodeScore w 38 < nodeScore w 14 ∧ nodeScore w 42 < nodeScore w 18 ∧ nodeScore w 20 < nodeScore w 47 ∧ nodeScore w 21 < nodeScore w 48
  | 64 => nodeScore w 24 = nodeScore w 40 ∧ nodeScore w 9 < nodeScore w 6 ∧ nodeScore w 30 < nodeScore w 12 ∧ nodeScore w 35 < nodeScore w 17 ∧ nodeScore w 39 < nodeScore w 21 ∧ nodeScore w 26 < nodeScore w 41 ∧ nodeScore w 27 < nodeScore w 42
  | 65 => nodeScore w 24 = nodeScore w 40 ∧ nodeScore w 6 < nodeScore w 9 ∧ nodeScore w 12 < nodeScore w 30 ∧ nodeScore w 17 < nodeScore w 35 ∧ nodeScore w 21 < nodeScore w 39 ∧ nodeScore w 41 < nodeScore w 26 ∧ nodeScore w 42 < nodeScore w 27
  | 66 => nodeScore w 12 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 1 ∧ nodeScore w 40 < nodeScore w 7 ∧ nodeScore w 55 < nodeScore w 8 ∧ nodeScore w 65 < nodeScore w 9 ∧ nodeScore w 68 < nodeScore w 10 ∧ nodeScore w 69 < nodeScore w 11
  | 67 => nodeScore w 21 = nodeScore w 45 ∧ nodeScore w 10 < nodeScore w 3 ∧ nodeScore w 31 < nodeScore w 9 ∧ nodeScore w 36 < nodeScore w 14 ∧ nodeScore w 40 < nodeScore w 18 ∧ nodeScore w 43 < nodeScore w 19 ∧ nodeScore w 44 < nodeScore w 20
  | 68 => nodeScore w 24 = nodeScore w 42 ∧ nodeScore w 9 < nodeScore w 4 ∧ nodeScore w 30 < nodeScore w 10 ∧ nodeScore w 35 < nodeScore w 15 ∧ nodeScore w 39 < nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 22 ∧ nodeScore w 41 < nodeScore w 23
  | 69 => nodeScore w 24 = nodeScore w 42 ∧ nodeScore w 4 < nodeScore w 9 ∧ nodeScore w 10 < nodeScore w 30 ∧ nodeScore w 15 < nodeScore w 35 ∧ nodeScore w 19 < nodeScore w 39 ∧ nodeScore w 22 < nodeScore w 40 ∧ nodeScore w 23 < nodeScore w 41
  | 70 => nodeScore w 9 = nodeScore w 26 ∧ nodeScore w 30 < nodeScore w 47 ∧ nodeScore w 35 < nodeScore w 62 ∧ nodeScore w 39 < nodeScore w 72 ∧ nodeScore w 40 < nodeScore w 78 ∧ nodeScore w 41 < nodeScore w 81 ∧ nodeScore w 42 < nodeScore w 82
  | 71 => nodeScore w 11 = nodeScore w 21 ∧ nodeScore w 32 < nodeScore w 42 ∧ nodeScore w 37 < nodeScore w 57 ∧ nodeScore w 41 < nodeScore w 67 ∧ nodeScore w 44 < nodeScore w 70 ∧ nodeScore w 46 < nodeScore w 72 ∧ nodeScore w 47 < nodeScore w 73
  | 72 => nodeScore w 12 = nodeScore w 20 ∧ nodeScore w 33 < nodeScore w 41 ∧ nodeScore w 38 < nodeScore w 56 ∧ nodeScore w 42 < nodeScore w 66 ∧ nodeScore w 45 < nodeScore w 69 ∧ nodeScore w 47 < nodeScore w 71 ∧ nodeScore w 48 < nodeScore w 72
  | 73 => nodeScore w 12 = nodeScore w 20 ∧ nodeScore w 41 < nodeScore w 33 ∧ nodeScore w 56 < nodeScore w 38 ∧ nodeScore w 66 < nodeScore w 42 ∧ nodeScore w 69 < nodeScore w 45 ∧ nodeScore w 71 < nodeScore w 47 ∧ nodeScore w 72 < nodeScore w 48
  | 74 => nodeScore w 9 = nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 3 ∧ nodeScore w 14 < nodeScore w 62 ∧ nodeScore w 18 < nodeScore w 72 ∧ nodeScore w 19 < nodeScore w 78 ∧ nodeScore w 20 < nodeScore w 81 ∧ nodeScore w 21 < nodeScore w 82
  | 75 => nodeScore w 11 = nodeScore w 42 ∧ nodeScore w 21 < nodeScore w 5 ∧ nodeScore w 16 < nodeScore w 57 ∧ nodeScore w 20 < nodeScore w 67 ∧ nodeScore w 23 < nodeScore w 70 ∧ nodeScore w 25 < nodeScore w 72 ∧ nodeScore w 26 < nodeScore w 73
  | 76 => nodeScore w 12 = nodeScore w 41 ∧ nodeScore w 20 < nodeScore w 6 ∧ nodeScore w 17 < nodeScore w 56 ∧ nodeScore w 21 < nodeScore w 66 ∧ nodeScore w 24 < nodeScore w 69 ∧ nodeScore w 26 < nodeScore w 71 ∧ nodeScore w 27 < nodeScore w 72
  | 77 => nodeScore w 12 = nodeScore w 41 ∧ nodeScore w 6 < nodeScore w 20 ∧ nodeScore w 56 < nodeScore w 17 ∧ nodeScore w 66 < nodeScore w 21 ∧ nodeScore w 69 < nodeScore w 24 ∧ nodeScore w 71 < nodeScore w 26 ∧ nodeScore w 72 < nodeScore w 27
  | 78 => nodeScore w 9 = nodeScore w 72 ∧ nodeScore w 26 < nodeScore w 1 ∧ nodeScore w 47 < nodeScore w 7 ∧ nodeScore w 62 < nodeScore w 8 ∧ nodeScore w 10 < nodeScore w 78 ∧ nodeScore w 11 < nodeScore w 81 ∧ nodeScore w 12 < nodeScore w 82
  | 79 => nodeScore w 20 = nodeScore w 42 ∧ nodeScore w 12 < nodeScore w 5 ∧ nodeScore w 33 < nodeScore w 11 ∧ nodeScore w 38 < nodeScore w 16 ∧ nodeScore w 23 < nodeScore w 45 ∧ nodeScore w 25 < nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 48
  | 80 => nodeScore w 21 = nodeScore w 41 ∧ nodeScore w 11 < nodeScore w 6 ∧ nodeScore w 32 < nodeScore w 12 ∧ nodeScore w 37 < nodeScore w 17 ∧ nodeScore w 24 < nodeScore w 44 ∧ nodeScore w 26 < nodeScore w 46 ∧ nodeScore w 27 < nodeScore w 47
  | 81 => nodeScore w 21 = nodeScore w 41 ∧ nodeScore w 6 < nodeScore w 11 ∧ nodeScore w 12 < nodeScore w 32 ∧ nodeScore w 17 < nodeScore w 37 ∧ nodeScore w 44 < nodeScore w 24 ∧ nodeScore w 46 < nodeScore w 26 ∧ nodeScore w 47 < nodeScore w 27
  | 82 => nodeScore w 11 = nodeScore w 72 ∧ nodeScore w 21 < nodeScore w 1 ∧ nodeScore w 42 < nodeScore w 7 ∧ nodeScore w 57 < nodeScore w 8 ∧ nodeScore w 67 < nodeScore w 9 ∧ nodeScore w 70 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 73
  | 83 => nodeScore w 20 = nodeScore w 47 ∧ nodeScore w 12 < nodeScore w 3 ∧ nodeScore w 33 < nodeScore w 9 ∧ nodeScore w 38 < nodeScore w 14 ∧ nodeScore w 42 < nodeScore w 18 ∧ nodeScore w 45 < nodeScore w 19 ∧ nodeScore w 21 < nodeScore w 48
  | 84 => nodeScore w 26 = nodeScore w 41 ∧ nodeScore w 9 < nodeScore w 6 ∧ nodeScore w 30 < nodeScore w 12 ∧ nodeScore w 35 < nodeScore w 17 ∧ nodeScore w 39 < nodeScore w 21 ∧ nodeScore w 40 < nodeScore w 24 ∧ nodeScore w 27 < nodeScore w 42
  | 85 => nodeScore w 26 = nodeScore w 41 ∧ nodeScore w 6 < nodeScore w 9 ∧ nodeScore w 12 < nodeScore w 30 ∧ nodeScore w 17 < nodeScore w 35 ∧ nodeScore w 21 < nodeScore w 39 ∧ nodeScore w 24 < nodeScore w 40 ∧ nodeScore w 42 < nodeScore w 27
  | 86 => nodeScore w 12 = nodeScore w 72 ∧ nodeScore w 20 < nodeScore w 1 ∧ nodeScore w 41 < nodeScore w 7 ∧ nodeScore w 56 < nodeScore w 8 ∧ nodeScore w 66 < nodeScore w 9 ∧ nodeScore w 69 < nodeScore w 10 ∧ nodeScore w 71 < nodeScore w 11
  | 87 => nodeScore w 21 = nodeScore w 47 ∧ nodeScore w 11 < nodeScore w 3 ∧ nodeScore w 32 < nodeScore w 9 ∧ nodeScore w 37 < nodeScore w 14 ∧ nodeScore w 41 < nodeScore w 18 ∧ nodeScore w 44 < nodeScore w 19 ∧ nodeScore w 46 < nodeScore w 20
  | 88 => nodeScore w 26 = nodeScore w 42 ∧ nodeScore w 9 < nodeScore w 5 ∧ nodeScore w 30 < nodeScore w 11 ∧ nodeScore w 35 < nodeScore w 16 ∧ nodeScore w 39 < nodeScore w 20 ∧ nodeScore w 40 < nodeScore w 23 ∧ nodeScore w 41 < nodeScore w 25
  | 89 => nodeScore w 26 = nodeScore w 42 ∧ nodeScore w 5 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 30 ∧ nodeScore w 16 < nodeScore w 35 ∧ nodeScore w 20 < nodeScore w 39 ∧ nodeScore w 23 < nodeScore w 40 ∧ nodeScore w 25 < nodeScore w 41
  | 90 => nodeScore w 10 = nodeScore w 26 ∧ nodeScore w 31 < nodeScore w 47 ∧ nodeScore w 36 < nodeScore w 62 ∧ nodeScore w 40 < nodeScore w 72 ∧ nodeScore w 43 < nodeScore w 78 ∧ nodeScore w 44 < nodeScore w 81 ∧ nodeScore w 45 < nodeScore w 82
  | 91 => nodeScore w 11 = nodeScore w 24 ∧ nodeScore w 32 < nodeScore w 45 ∧ nodeScore w 37 < nodeScore w 60 ∧ nodeScore w 41 < nodeScore w 70 ∧ nodeScore w 44 < nodeScore w 76 ∧ nodeScore w 46 < nodeScore w 78 ∧ nodeScore w 47 < nodeScore w 79
  | 92 => nodeScore w 12 = nodeScore w 23 ∧ nodeScore w 33 < nodeScore w 44 ∧ nodeScore w 38 < nodeScore w 59 ∧ nodeScore w 42 < nodeScore w 69 ∧ nodeScore w 45 < nodeScore w 75 ∧ nodeScore w 47 < nodeScore w 77 ∧ nodeScore w 48 < nodeScore w 78
  | 93 => nodeScore w 12 = nodeScore w 23 ∧ nodeScore w 44 < nodeScore w 33 ∧ nodeScore w 59 < nodeScore w 38 ∧ nodeScore w 69 < nodeScore w 42 ∧ nodeScore w 75 < nodeScore w 45 ∧ nodeScore w 77 < nodeScore w 47 ∧ nodeScore w 78 < nodeScore w 48
  | 94 => nodeScore w 10 = nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 4 ∧ nodeScore w 15 < nodeScore w 62 ∧ nodeScore w 19 < nodeScore w 72 ∧ nodeScore w 22 < nodeScore w 78 ∧ nodeScore w 23 < nodeScore w 81 ∧ nodeScore w 24 < nodeScore w 82
  | 95 => nodeScore w 11 = nodeScore w 45 ∧ nodeScore w 24 < nodeScore w 5 ∧ nodeScore w 16 < nodeScore w 60 ∧ nodeScore w 20 < nodeScore w 70 ∧ nodeScore w 23 < nodeScore w 76 ∧ nodeScore w 25 < nodeScore w 78 ∧ nodeScore w 26 < nodeScore w 79
  | 96 => nodeScore w 12 = nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 6 ∧ nodeScore w 17 < nodeScore w 59 ∧ nodeScore w 21 < nodeScore w 69 ∧ nodeScore w 24 < nodeScore w 75 ∧ nodeScore w 26 < nodeScore w 77 ∧ nodeScore w 27 < nodeScore w 78
  | 97 => nodeScore w 12 = nodeScore w 44 ∧ nodeScore w 6 < nodeScore w 23 ∧ nodeScore w 59 < nodeScore w 17 ∧ nodeScore w 69 < nodeScore w 21 ∧ nodeScore w 75 < nodeScore w 24 ∧ nodeScore w 77 < nodeScore w 26 ∧ nodeScore w 78 < nodeScore w 27
  | 98 => nodeScore w 10 = nodeScore w 78 ∧ nodeScore w 26 < nodeScore w 1 ∧ nodeScore w 47 < nodeScore w 7 ∧ nodeScore w 62 < nodeScore w 8 ∧ nodeScore w 72 < nodeScore w 9 ∧ nodeScore w 11 < nodeScore w 81 ∧ nodeScore w 12 < nodeScore w 82
  | 99 => nodeScore w 23 = nodeScore w 45 ∧ nodeScore w 12 < nodeScore w 5 ∧ nodeScore w 33 < nodeScore w 11 ∧ nodeScore w 38 < nodeScore w 16 ∧ nodeScore w 42 < nodeScore w 20 ∧ nodeScore w 25 < nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 48
  | 100 => nodeScore w 24 = nodeScore w 44 ∧ nodeScore w 11 < nodeScore w 6 ∧ nodeScore w 32 < nodeScore w 12 ∧ nodeScore w 37 < nodeScore w 17 ∧ nodeScore w 41 < nodeScore w 21 ∧ nodeScore w 26 < nodeScore w 46 ∧ nodeScore w 27 < nodeScore w 47
  | 101 => nodeScore w 24 = nodeScore w 44 ∧ nodeScore w 6 < nodeScore w 11 ∧ nodeScore w 12 < nodeScore w 32 ∧ nodeScore w 17 < nodeScore w 37 ∧ nodeScore w 21 < nodeScore w 41 ∧ nodeScore w 46 < nodeScore w 26 ∧ nodeScore w 47 < nodeScore w 27
  | 102 => nodeScore w 11 = nodeScore w 78 ∧ nodeScore w 24 < nodeScore w 1 ∧ nodeScore w 45 < nodeScore w 7 ∧ nodeScore w 60 < nodeScore w 8 ∧ nodeScore w 70 < nodeScore w 9 ∧ nodeScore w 76 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 79
  | 103 => nodeScore w 23 = nodeScore w 47 ∧ nodeScore w 12 < nodeScore w 4 ∧ nodeScore w 33 < nodeScore w 10 ∧ nodeScore w 38 < nodeScore w 15 ∧ nodeScore w 42 < nodeScore w 19 ∧ nodeScore w 45 < nodeScore w 22 ∧ nodeScore w 24 < nodeScore w 48
  | 104 => nodeScore w 26 = nodeScore w 44 ∧ nodeScore w 10 < nodeScore w 6 ∧ nodeScore w 31 < nodeScore w 12 ∧ nodeScore w 36 < nodeScore w 17 ∧ nodeScore w 40 < nodeScore w 21 ∧ nodeScore w 43 < nodeScore w 24 ∧ nodeScore w 27 < nodeScore w 45
  | 105 => nodeScore w 26 = nodeScore w 44 ∧ nodeScore w 6 < nodeScore w 10 ∧ nodeScore w 12 < nodeScore w 31 ∧ nodeScore w 17 < nodeScore w 36 ∧ nodeScore w 21 < nodeScore w 40 ∧ nodeScore w 24 < nodeScore w 43 ∧ nodeScore w 45 < nodeScore w 27
  | 106 => nodeScore w 12 = nodeScore w 78 ∧ nodeScore w 23 < nodeScore w 1 ∧ nodeScore w 44 < nodeScore w 7 ∧ nodeScore w 59 < nodeScore w 8 ∧ nodeScore w 69 < nodeScore w 9 ∧ nodeScore w 75 < nodeScore w 10 ∧ nodeScore w 77 < nodeScore w 11
  | 107 => nodeScore w 24 = nodeScore w 47 ∧ nodeScore w 11 < nodeScore w 4 ∧ nodeScore w 32 < nodeScore w 10 ∧ nodeScore w 37 < nodeScore w 15 ∧ nodeScore w 41 < nodeScore w 19 ∧ nodeScore w 44 < nodeScore w 22 ∧ nodeScore w 46 < nodeScore w 23
  | 108 => nodeScore w 26 = nodeScore w 45 ∧ nodeScore w 10 < nodeScore w 5 ∧ nodeScore w 31 < nodeScore w 11 ∧ nodeScore w 36 < nodeScore w 16 ∧ nodeScore w 40 < nodeScore w 20 ∧ nodeScore w 43 < nodeScore w 23 ∧ nodeScore w 44 < nodeScore w 25
  | 109 => nodeScore w 26 = nodeScore w 45 ∧ nodeScore w 5 < nodeScore w 10 ∧ nodeScore w 11 < nodeScore w 31 ∧ nodeScore w 16 < nodeScore w 36 ∧ nodeScore w 20 < nodeScore w 40 ∧ nodeScore w 23 < nodeScore w 43 ∧ nodeScore w 25 < nodeScore w 44
  | 110 => nodeScore w 14 = nodeScore w 23 ∧ nodeScore w 35 < nodeScore w 44 ∧ nodeScore w 50 < nodeScore w 59 ∧ nodeScore w 54 < nodeScore w 69 ∧ nodeScore w 55 < nodeScore w 75 ∧ nodeScore w 56 < nodeScore w 77 ∧ nodeScore w 57 < nodeScore w 78
  | 111 => nodeScore w 15 = nodeScore w 20 ∧ nodeScore w 36 < nodeScore w 41 ∧ nodeScore w 51 < nodeScore w 56 ∧ nodeScore w 55 < nodeScore w 66 ∧ nodeScore w 58 < nodeScore w 69 ∧ nodeScore w 59 < nodeScore w 71 ∧ nodeScore w 60 < nodeScore w 72
  | 112 => nodeScore w 16 = nodeScore w 19 ∧ nodeScore w 37 < nodeScore w 40 ∧ nodeScore w 52 < nodeScore w 55 ∧ nodeScore w 56 < nodeScore w 65 ∧ nodeScore w 59 < nodeScore w 68 ∧ nodeScore w 61 < nodeScore w 69 ∧ nodeScore w 62 < nodeScore w 70
  | 113 => nodeScore w 16 = nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 37 ∧ nodeScore w 55 < nodeScore w 52 ∧ nodeScore w 65 < nodeScore w 56 ∧ nodeScore w 68 < nodeScore w 59 ∧ nodeScore w 69 < nodeScore w 61 ∧ nodeScore w 70 < nodeScore w 62
  | 114 => nodeScore w 14 = nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 3 ∧ nodeScore w 44 < nodeScore w 9 ∧ nodeScore w 18 < nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 75 ∧ nodeScore w 20 < nodeScore w 77 ∧ nodeScore w 21 < nodeScore w 78
  | 115 => nodeScore w 15 = nodeScore w 56 ∧ nodeScore w 20 < nodeScore w 4 ∧ nodeScore w 41 < nodeScore w 10 ∧ nodeScore w 19 < nodeScore w 66 ∧ nodeScore w 22 < nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 71 ∧ nodeScore w 24 < nodeScore w 72
  | 116 => nodeScore w 16 = nodeScore w 55 ∧ nodeScore w 19 < nodeScore w 5 ∧ nodeScore w 40 < nodeScore w 11 ∧ nodeScore w 20 < nodeScore w 65 ∧ nodeScore w 23 < nodeScore w 68 ∧ nodeScore w 25 < nodeScore w 69 ∧ nodeScore w 26 < nodeScore w 70
  | 117 => nodeScore w 16 = nodeScore w 55 ∧ nodeScore w 5 < nodeScore w 19 ∧ nodeScore w 11 < nodeScore w 40 ∧ nodeScore w 65 < nodeScore w 20 ∧ nodeScore w 68 < nodeScore w 23 ∧ nodeScore w 69 < nodeScore w 25 ∧ nodeScore w 70 < nodeScore w 26
  | 118 => nodeScore w 14 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 2 ∧ nodeScore w 44 < nodeScore w 8 ∧ nodeScore w 59 < nodeScore w 13 ∧ nodeScore w 15 < nodeScore w 75 ∧ nodeScore w 16 < nodeScore w 77 ∧ nodeScore w 17 < nodeScore w 78
  | 119 => nodeScore w 19 = nodeScore w 56 ∧ nodeScore w 16 < nodeScore w 4 ∧ nodeScore w 37 < nodeScore w 10 ∧ nodeScore w 52 < nodeScore w 15 ∧ nodeScore w 22 < nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 61 ∧ nodeScore w 24 < nodeScore w 62
  | 120 => nodeScore w 20 = nodeScore w 55 ∧ nodeScore w 15 < nodeScore w 5 ∧ nodeScore w 36 < nodeScore w 11 ∧ nodeScore w 51 < nodeScore w 16 ∧ nodeScore w 23 < nodeScore w 58 ∧ nodeScore w 25 < nodeScore w 59 ∧ nodeScore w 26 < nodeScore w 60
  | 121 => nodeScore w 20 = nodeScore w 55 ∧ nodeScore w 5 < nodeScore w 15 ∧ nodeScore w 11 < nodeScore w 36 ∧ nodeScore w 16 < nodeScore w 51 ∧ nodeScore w 58 < nodeScore w 23 ∧ nodeScore w 59 < nodeScore w 25 ∧ nodeScore w 60 < nodeScore w 26
  | 122 => nodeScore w 15 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 2 ∧ nodeScore w 41 < nodeScore w 8 ∧ nodeScore w 56 < nodeScore w 13 ∧ nodeScore w 66 < nodeScore w 14 ∧ nodeScore w 16 < nodeScore w 71 ∧ nodeScore w 17 < nodeScore w 72
  | 123 => nodeScore w 19 = nodeScore w 59 ∧ nodeScore w 16 < nodeScore w 3 ∧ nodeScore w 37 < nodeScore w 9 ∧ nodeScore w 52 < nodeScore w 14 ∧ nodeScore w 56 < nodeScore w 18 ∧ nodeScore w 20 < nodeScore w 61 ∧ nodeScore w 21 < nodeScore w 62
  | 124 => nodeScore w 23 = nodeScore w 55 ∧ nodeScore w 14 < nodeScore w 5 ∧ nodeScore w 35 < nodeScore w 11 ∧ nodeScore w 50 < nodeScore w 16 ∧ nodeScore w 54 < nodeScore w 20 ∧ nodeScore w 25 < nodeScore w 56 ∧ nodeScore w 26 < nodeScore w 57
  | 125 => nodeScore w 23 = nodeScore w 55 ∧ nodeScore w 5 < nodeScore w 14 ∧ nodeScore w 11 < nodeScore w 35 ∧ nodeScore w 16 < nodeScore w 50 ∧ nodeScore w 20 < nodeScore w 54 ∧ nodeScore w 56 < nodeScore w 25 ∧ nodeScore w 57 < nodeScore w 26
  | 126 => nodeScore w 16 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 2 ∧ nodeScore w 40 < nodeScore w 8 ∧ nodeScore w 55 < nodeScore w 13 ∧ nodeScore w 65 < nodeScore w 14 ∧ nodeScore w 68 < nodeScore w 15 ∧ nodeScore w 17 < nodeScore w 70
  | 127 => nodeScore w 20 = nodeScore w 59 ∧ nodeScore w 15 < nodeScore w 3 ∧ nodeScore w 36 < nodeScore w 9 ∧ nodeScore w 51 < nodeScore w 14 ∧ nodeScore w 55 < nodeScore w 18 ∧ nodeScore w 58 < nodeScore w 19 ∧ nodeScore w 21 < nodeScore w 60
  | 128 => nodeScore w 23 = nodeScore w 56 ∧ nodeScore w 14 < nodeScore w 4 ∧ nodeScore w 35 < nodeScore w 10 ∧ nodeScore w 50 < nodeScore w 15 ∧ nodeScore w 54 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 22 ∧ nodeScore w 24 < nodeScore w 57
  | 129 => nodeScore w 23 = nodeScore w 56 ∧ nodeScore w 4 < nodeScore w 14 ∧ nodeScore w 10 < nodeScore w 35 ∧ nodeScore w 15 < nodeScore w 50 ∧ nodeScore w 19 < nodeScore w 54 ∧ nodeScore w 22 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 24
  | 130 => nodeScore w 14 = nodeScore w 24 ∧ nodeScore w 35 < nodeScore w 45 ∧ nodeScore w 50 < nodeScore w 60 ∧ nodeScore w 54 < nodeScore w 70 ∧ nodeScore w 55 < nodeScore w 76 ∧ nodeScore w 56 < nodeScore w 78 ∧ nodeScore w 57 < nodeScore w 79
  | 131 => nodeScore w 15 = nodeScore w 21 ∧ nodeScore w 36 < nodeScore w 42 ∧ nodeScore w 51 < nodeScore w 57 ∧ nodeScore w 55 < nodeScore w 67 ∧ nodeScore w 58 < nodeScore w 70 ∧ nodeScore w 59 < nodeScore w 72 ∧ nodeScore w 60 < nodeScore w 73
  | 132 => nodeScore w 17 = nodeScore w 19 ∧ nodeScore w 38 < nodeScore w 40 ∧ nodeScore w 53 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 65 ∧ nodeScore w 60 < nodeScore w 68 ∧ nodeScore w 62 < nodeScore w 69 ∧ nodeScore w 63 < nodeScore w 70
  | 133 => nodeScore w 17 = nodeScore w 19 ∧ nodeScore w 40 < nodeScore w 38 ∧ nodeScore w 55 < nodeScore w 53 ∧ nodeScore w 65 < nodeScore w 57 ∧ nodeScore w 68 < nodeScore w 60 ∧ nodeScore w 69 < nodeScore w 62 ∧ nodeScore w 70 < nodeScore w 63
  | 134 => nodeScore w 14 = nodeScore w 60 ∧ nodeScore w 24 < nodeScore w 3 ∧ nodeScore w 45 < nodeScore w 9 ∧ nodeScore w 18 < nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 76 ∧ nodeScore w 20 < nodeScore w 78 ∧ nodeScore w 21 < nodeScore w 79
  | 135 => nodeScore w 15 = nodeScore w 57 ∧ nodeScore w 21 < nodeScore w 4 ∧ nodeScore w 42 < nodeScore w 10 ∧ nodeScore w 19 < nodeScore w 67 ∧ nodeScore w 22 < nodeScore w 70 ∧ nodeScore w 23 < nodeScore w 72 ∧ nodeScore w 24 < nodeScore w 73
  | 136 => nodeScore w 17 = nodeScore w 55 ∧ nodeScore w 19 < nodeScore w 6 ∧ nodeScore w 40 < nodeScore w 12 ∧ nodeScore w 21 < nodeScore w 65 ∧ nodeScore w 24 < nodeScore w 68 ∧ nodeScore w 26 < nodeScore w 69 ∧ nodeScore w 27 < nodeScore w 70
  | 137 => nodeScore w 17 = nodeScore w 55 ∧ nodeScore w 6 < nodeScore w 19 ∧ nodeScore w 12 < nodeScore w 40 ∧ nodeScore w 65 < nodeScore w 21 ∧ nodeScore w 68 < nodeScore w 24 ∧ nodeScore w 69 < nodeScore w 26 ∧ nodeScore w 70 < nodeScore w 27
  | 138 => nodeScore w 14 = nodeScore w 70 ∧ nodeScore w 24 < nodeScore w 2 ∧ nodeScore w 45 < nodeScore w 8 ∧ nodeScore w 60 < nodeScore w 13 ∧ nodeScore w 15 < nodeScore w 76 ∧ nodeScore w 16 < nodeScore w 78 ∧ nodeScore w 17 < nodeScore w 79
  | 139 => nodeScore w 19 = nodeScore w 57 ∧ nodeScore w 17 < nodeScore w 4 ∧ nodeScore w 38 < nodeScore w 10 ∧ nodeScore w 53 < nodeScore w 15 ∧ nodeScore w 22 < nodeScore w 60 ∧ nodeScore w 23 < nodeScore w 62 ∧ nodeScore w 24 < nodeScore w 63
  | 140 => nodeScore w 21 = nodeScore w 55 ∧ nodeScore w 15 < nodeScore w 6 ∧ nodeScore w 36 < nodeScore w 12 ∧ nodeScore w 51 < nodeScore w 17 ∧ nodeScore w 24 < nodeScore w 58 ∧ nodeScore w 26 < nodeScore w 59 ∧ nodeScore w 27 < nodeScore w 60
  | 141 => nodeScore w 21 = nodeScore w 55 ∧ nodeScore w 6 < nodeScore w 15 ∧ nodeScore w 12 < nodeScore w 36 ∧ nodeScore w 17 < nodeScore w 51 ∧ nodeScore w 58 < nodeScore w 24 ∧ nodeScore w 59 < nodeScore w 26 ∧ nodeScore w 60 < nodeScore w 27
  | 142 => nodeScore w 15 = nodeScore w 70 ∧ nodeScore w 21 < nodeScore w 2 ∧ nodeScore w 42 < nodeScore w 8 ∧ nodeScore w 57 < nodeScore w 13 ∧ nodeScore w 67 < nodeScore w 14 ∧ nodeScore w 16 < nodeScore w 72 ∧ nodeScore w 17 < nodeScore w 73
  | 143 => nodeScore w 19 = nodeScore w 60 ∧ nodeScore w 17 < nodeScore w 3 ∧ nodeScore w 38 < nodeScore w 9 ∧ nodeScore w 53 < nodeScore w 14 ∧ nodeScore w 57 < nodeScore w 18 ∧ nodeScore w 20 < nodeScore w 62 ∧ nodeScore w 21 < nodeScore w 63
  | 144 => nodeScore w 24 = nodeScore w 55 ∧ nodeScore w 14 < nodeScore w 6 ∧ nodeScore w 35 < nodeScore w 12 ∧ nodeScore w 50 < nodeScore w 17 ∧ nodeScore w 54 < nodeScore w 21 ∧ nodeScore w 26 < nodeScore w 56 ∧ nodeScore w 27 < nodeScore w 57
  | 145 => nodeScore w 24 = nodeScore w 55 ∧ nodeScore w 6 < nodeScore w 14 ∧ nodeScore w 12 < nodeScore w 35 ∧ nodeScore w 17 < nodeScore w 50 ∧ nodeScore w 21 < nodeScore w 54 ∧ nodeScore w 56 < nodeScore w 26 ∧ nodeScore w 57 < nodeScore w 27
  | 146 => nodeScore w 17 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 2 ∧ nodeScore w 40 < nodeScore w 8 ∧ nodeScore w 55 < nodeScore w 13 ∧ nodeScore w 65 < nodeScore w 14 ∧ nodeScore w 68 < nodeScore w 15 ∧ nodeScore w 69 < nodeScore w 16
  | 147 => nodeScore w 21 = nodeScore w 60 ∧ nodeScore w 15 < nodeScore w 3 ∧ nodeScore w 36 < nodeScore w 9 ∧ nodeScore w 51 < nodeScore w 14 ∧ nodeScore w 55 < nodeScore w 18 ∧ nodeScore w 58 < nodeScore w 19 ∧ nodeScore w 59 < nodeScore w 20
  | 148 => nodeScore w 24 = nodeScore w 57 ∧ nodeScore w 14 < nodeScore w 4 ∧ nodeScore w 35 < nodeScore w 10 ∧ nodeScore w 50 < nodeScore w 15 ∧ nodeScore w 54 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 22 ∧ nodeScore w 56 < nodeScore w 23
  | 149 => nodeScore w 24 = nodeScore w 57 ∧ nodeScore w 4 < nodeScore w 14 ∧ nodeScore w 10 < nodeScore w 35 ∧ nodeScore w 15 < nodeScore w 50 ∧ nodeScore w 19 < nodeScore w 54 ∧ nodeScore w 22 < nodeScore w 55 ∧ nodeScore w 23 < nodeScore w 56
  | 150 => nodeScore w 14 = nodeScore w 26 ∧ nodeScore w 35 < nodeScore w 47 ∧ nodeScore w 50 < nodeScore w 62 ∧ nodeScore w 54 < nodeScore w 72 ∧ nodeScore w 55 < nodeScore w 78 ∧ nodeScore w 56 < nodeScore w 81 ∧ nodeScore w 57 < nodeScore w 82
  | 151 => nodeScore w 16 = nodeScore w 21 ∧ nodeScore w 37 < nodeScore w 42 ∧ nodeScore w 52 < nodeScore w 57 ∧ nodeScore w 56 < nodeScore w 67 ∧ nodeScore w 59 < nodeScore w 70 ∧ nodeScore w 61 < nodeScore w 72 ∧ nodeScore w 62 < nodeScore w 73
  | 152 => nodeScore w 17 = nodeScore w 20 ∧ nodeScore w 38 < nodeScore w 41 ∧ nodeScore w 53 < nodeScore w 56 ∧ nodeScore w 57 < nodeScore w 66 ∧ nodeScore w 60 < nodeScore w 69 ∧ nodeScore w 62 < nodeScore w 71 ∧ nodeScore w 63 < nodeScore w 72
  | 153 => nodeScore w 17 = nodeScore w 20 ∧ nodeScore w 41 < nodeScore w 38 ∧ nodeScore w 56 < nodeScore w 53 ∧ nodeScore w 66 < nodeScore w 57 ∧ nodeScore w 69 < nodeScore w 60 ∧ nodeScore w 71 < nodeScore w 62 ∧ nodeScore w 72 < nodeScore w 63
  | 154 => nodeScore w 14 = nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 3 ∧ nodeScore w 47 < nodeScore w 9 ∧ nodeScore w 18 < nodeScore w 72 ∧ nodeScore w 19 < nodeScore w 78 ∧ nodeScore w 20 < nodeScore w 81 ∧ nodeScore w 21 < nodeScore w 82
  | 155 => nodeScore w 16 = nodeScore w 57 ∧ nodeScore w 21 < nodeScore w 5 ∧ nodeScore w 42 < nodeScore w 11 ∧ nodeScore w 20 < nodeScore w 67 ∧ nodeScore w 23 < nodeScore w 70 ∧ nodeScore w 25 < nodeScore w 72 ∧ nodeScore w 26 < nodeScore w 73
  | 156 => nodeScore w 17 = nodeScore w 56 ∧ nodeScore w 20 < nodeScore w 6 ∧ nodeScore w 41 < nodeScore w 12 ∧ nodeScore w 21 < nodeScore w 66 ∧ nodeScore w 24 < nodeScore w 69 ∧ nodeScore w 26 < nodeScore w 71 ∧ nodeScore w 27 < nodeScore w 72
  | 157 => nodeScore w 17 = nodeScore w 56 ∧ nodeScore w 6 < nodeScore w 20 ∧ nodeScore w 12 < nodeScore w 41 ∧ nodeScore w 66 < nodeScore w 21 ∧ nodeScore w 69 < nodeScore w 24 ∧ nodeScore w 71 < nodeScore w 26 ∧ nodeScore w 72 < nodeScore w 27
  | 158 => nodeScore w 14 = nodeScore w 72 ∧ nodeScore w 26 < nodeScore w 2 ∧ nodeScore w 47 < nodeScore w 8 ∧ nodeScore w 62 < nodeScore w 13 ∧ nodeScore w 15 < nodeScore w 78 ∧ nodeScore w 16 < nodeScore w 81 ∧ nodeScore w 17 < nodeScore w 82
  | 159 => nodeScore w 20 = nodeScore w 57 ∧ nodeScore w 17 < nodeScore w 5 ∧ nodeScore w 38 < nodeScore w 11 ∧ nodeScore w 53 < nodeScore w 16 ∧ nodeScore w 23 < nodeScore w 60 ∧ nodeScore w 25 < nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 63
  | 160 => nodeScore w 21 = nodeScore w 56 ∧ nodeScore w 16 < nodeScore w 6 ∧ nodeScore w 37 < nodeScore w 12 ∧ nodeScore w 52 < nodeScore w 17 ∧ nodeScore w 24 < nodeScore w 59 ∧ nodeScore w 26 < nodeScore w 61 ∧ nodeScore w 27 < nodeScore w 62
  | 161 => nodeScore w 21 = nodeScore w 56 ∧ nodeScore w 6 < nodeScore w 16 ∧ nodeScore w 12 < nodeScore w 37 ∧ nodeScore w 17 < nodeScore w 52 ∧ nodeScore w 59 < nodeScore w 24 ∧ nodeScore w 61 < nodeScore w 26 ∧ nodeScore w 62 < nodeScore w 27
  | 162 => nodeScore w 16 = nodeScore w 72 ∧ nodeScore w 21 < nodeScore w 2 ∧ nodeScore w 42 < nodeScore w 8 ∧ nodeScore w 57 < nodeScore w 13 ∧ nodeScore w 67 < nodeScore w 14 ∧ nodeScore w 70 < nodeScore w 15 ∧ nodeScore w 17 < nodeScore w 73
  | 163 => nodeScore w 20 = nodeScore w 62 ∧ nodeScore w 17 < nodeScore w 3 ∧ nodeScore w 38 < nodeScore w 9 ∧ nodeScore w 53 < nodeScore w 14 ∧ nodeScore w 57 < nodeScore w 18 ∧ nodeScore w 60 < nodeScore w 19 ∧ nodeScore w 21 < nodeScore w 63
  | 164 => nodeScore w 26 = nodeScore w 56 ∧ nodeScore w 14 < nodeScore w 6 ∧ nodeScore w 35 < nodeScore w 12 ∧ nodeScore w 50 < nodeScore w 17 ∧ nodeScore w 54 < nodeScore w 21 ∧ nodeScore w 55 < nodeScore w 24 ∧ nodeScore w 27 < nodeScore w 57
  | 165 => nodeScore w 26 = nodeScore w 56 ∧ nodeScore w 6 < nodeScore w 14 ∧ nodeScore w 12 < nodeScore w 35 ∧ nodeScore w 17 < nodeScore w 50 ∧ nodeScore w 21 < nodeScore w 54 ∧ nodeScore w 24 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 27
  | 166 => nodeScore w 17 = nodeScore w 72 ∧ nodeScore w 20 < nodeScore w 2 ∧ nodeScore w 41 < nodeScore w 8 ∧ nodeScore w 56 < nodeScore w 13 ∧ nodeScore w 66 < nodeScore w 14 ∧ nodeScore w 69 < nodeScore w 15 ∧ nodeScore w 71 < nodeScore w 16
  | 167 => nodeScore w 21 = nodeScore w 62 ∧ nodeScore w 16 < nodeScore w 3 ∧ nodeScore w 37 < nodeScore w 9 ∧ nodeScore w 52 < nodeScore w 14 ∧ nodeScore w 56 < nodeScore w 18 ∧ nodeScore w 59 < nodeScore w 19 ∧ nodeScore w 61 < nodeScore w 20
  | 168 => nodeScore w 26 = nodeScore w 57 ∧ nodeScore w 14 < nodeScore w 5 ∧ nodeScore w 35 < nodeScore w 11 ∧ nodeScore w 50 < nodeScore w 16 ∧ nodeScore w 54 < nodeScore w 20 ∧ nodeScore w 55 < nodeScore w 23 ∧ nodeScore w 56 < nodeScore w 25
  | 169 => nodeScore w 26 = nodeScore w 57 ∧ nodeScore w 5 < nodeScore w 14 ∧ nodeScore w 11 < nodeScore w 35 ∧ nodeScore w 16 < nodeScore w 50 ∧ nodeScore w 20 < nodeScore w 54 ∧ nodeScore w 23 < nodeScore w 55 ∧ nodeScore w 25 < nodeScore w 56
  | 170 => nodeScore w 15 = nodeScore w 26 ∧ nodeScore w 36 < nodeScore w 47 ∧ nodeScore w 51 < nodeScore w 62 ∧ nodeScore w 55 < nodeScore w 72 ∧ nodeScore w 58 < nodeScore w 78 ∧ nodeScore w 59 < nodeScore w 81 ∧ nodeScore w 60 < nodeScore w 82
  | 171 => nodeScore w 16 = nodeScore w 24 ∧ nodeScore w 37 < nodeScore w 45 ∧ nodeScore w 52 < nodeScore w 60 ∧ nodeScore w 56 < nodeScore w 70 ∧ nodeScore w 59 < nodeScore w 76 ∧ nodeScore w 61 < nodeScore w 78 ∧ nodeScore w 62 < nodeScore w 79
  | 172 => nodeScore w 17 = nodeScore w 23 ∧ nodeScore w 38 < nodeScore w 44 ∧ nodeScore w 53 < nodeScore w 59 ∧ nodeScore w 57 < nodeScore w 69 ∧ nodeScore w 60 < nodeScore w 75 ∧ nodeScore w 62 < nodeScore w 77 ∧ nodeScore w 63 < nodeScore w 78
  | 173 => nodeScore w 17 = nodeScore w 23 ∧ nodeScore w 44 < nodeScore w 38 ∧ nodeScore w 59 < nodeScore w 53 ∧ nodeScore w 69 < nodeScore w 57 ∧ nodeScore w 75 < nodeScore w 60 ∧ nodeScore w 77 < nodeScore w 62 ∧ nodeScore w 78 < nodeScore w 63
  | 174 => nodeScore w 15 = nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 4 ∧ nodeScore w 47 < nodeScore w 10 ∧ nodeScore w 19 < nodeScore w 72 ∧ nodeScore w 22 < nodeScore w 78 ∧ nodeScore w 23 < nodeScore w 81 ∧ nodeScore w 24 < nodeScore w 82
  | 175 => nodeScore w 16 = nodeScore w 60 ∧ nodeScore w 24 < nodeScore w 5 ∧ nodeScore w 45 < nodeScore w 11 ∧ nodeScore w 20 < nodeScore w 70 ∧ nodeScore w 23 < nodeScore w 76 ∧ nodeScore w 25 < nodeScore w 78 ∧ nodeScore w 26 < nodeScore w 79
  | 176 => nodeScore w 17 = nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 6 ∧ nodeScore w 44 < nodeScore w 12 ∧ nodeScore w 21 < nodeScore w 69 ∧ nodeScore w 24 < nodeScore w 75 ∧ nodeScore w 26 < nodeScore w 77 ∧ nodeScore w 27 < nodeScore w 78
  | 177 => nodeScore w 17 = nodeScore w 59 ∧ nodeScore w 6 < nodeScore w 23 ∧ nodeScore w 12 < nodeScore w 44 ∧ nodeScore w 69 < nodeScore w 21 ∧ nodeScore w 75 < nodeScore w 24 ∧ nodeScore w 77 < nodeScore w 26 ∧ nodeScore w 78 < nodeScore w 27
  | 178 => nodeScore w 15 = nodeScore w 78 ∧ nodeScore w 26 < nodeScore w 2 ∧ nodeScore w 47 < nodeScore w 8 ∧ nodeScore w 62 < nodeScore w 13 ∧ nodeScore w 72 < nodeScore w 14 ∧ nodeScore w 16 < nodeScore w 81 ∧ nodeScore w 17 < nodeScore w 82
  | 179 => nodeScore w 23 = nodeScore w 60 ∧ nodeScore w 17 < nodeScore w 5 ∧ nodeScore w 38 < nodeScore w 11 ∧ nodeScore w 53 < nodeScore w 16 ∧ nodeScore w 57 < nodeScore w 20 ∧ nodeScore w 25 < nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 63
  | 180 => nodeScore w 24 = nodeScore w 59 ∧ nodeScore w 16 < nodeScore w 6 ∧ nodeScore w 37 < nodeScore w 12 ∧ nodeScore w 52 < nodeScore w 17 ∧ nodeScore w 56 < nodeScore w 21 ∧ nodeScore w 26 < nodeScore w 61 ∧ nodeScore w 27 < nodeScore w 62
  | 181 => nodeScore w 24 = nodeScore w 59 ∧ nodeScore w 6 < nodeScore w 16 ∧ nodeScore w 12 < nodeScore w 37 ∧ nodeScore w 17 < nodeScore w 52 ∧ nodeScore w 21 < nodeScore w 56 ∧ nodeScore w 61 < nodeScore w 26 ∧ nodeScore w 62 < nodeScore w 27
  | 182 => nodeScore w 16 = nodeScore w 78 ∧ nodeScore w 24 < nodeScore w 2 ∧ nodeScore w 45 < nodeScore w 8 ∧ nodeScore w 60 < nodeScore w 13 ∧ nodeScore w 70 < nodeScore w 14 ∧ nodeScore w 76 < nodeScore w 15 ∧ nodeScore w 17 < nodeScore w 79
  | 183 => nodeScore w 23 = nodeScore w 62 ∧ nodeScore w 17 < nodeScore w 4 ∧ nodeScore w 38 < nodeScore w 10 ∧ nodeScore w 53 < nodeScore w 15 ∧ nodeScore w 57 < nodeScore w 19 ∧ nodeScore w 60 < nodeScore w 22 ∧ nodeScore w 24 < nodeScore w 63
  | 184 => nodeScore w 26 = nodeScore w 59 ∧ nodeScore w 15 < nodeScore w 6 ∧ nodeScore w 36 < nodeScore w 12 ∧ nodeScore w 51 < nodeScore w 17 ∧ nodeScore w 55 < nodeScore w 21 ∧ nodeScore w 58 < nodeScore w 24 ∧ nodeScore w 27 < nodeScore w 60
  | 185 => nodeScore w 26 = nodeScore w 59 ∧ nodeScore w 6 < nodeScore w 15 ∧ nodeScore w 12 < nodeScore w 36 ∧ nodeScore w 17 < nodeScore w 51 ∧ nodeScore w 21 < nodeScore w 55 ∧ nodeScore w 24 < nodeScore w 58 ∧ nodeScore w 60 < nodeScore w 27
  | 186 => nodeScore w 17 = nodeScore w 78 ∧ nodeScore w 23 < nodeScore w 2 ∧ nodeScore w 44 < nodeScore w 8 ∧ nodeScore w 59 < nodeScore w 13 ∧ nodeScore w 69 < nodeScore w 14 ∧ nodeScore w 75 < nodeScore w 15 ∧ nodeScore w 77 < nodeScore w 16
  | 187 => nodeScore w 24 = nodeScore w 62 ∧ nodeScore w 16 < nodeScore w 4 ∧ nodeScore w 37 < nodeScore w 10 ∧ nodeScore w 52 < nodeScore w 15 ∧ nodeScore w 56 < nodeScore w 19 ∧ nodeScore w 59 < nodeScore w 22 ∧ nodeScore w 61 < nodeScore w 23
  | 188 => nodeScore w 26 = nodeScore w 60 ∧ nodeScore w 15 < nodeScore w 5 ∧ nodeScore w 36 < nodeScore w 11 ∧ nodeScore w 51 < nodeScore w 16 ∧ nodeScore w 55 < nodeScore w 20 ∧ nodeScore w 58 < nodeScore w 23 ∧ nodeScore w 59 < nodeScore w 25
  | 189 => nodeScore w 26 = nodeScore w 60 ∧ nodeScore w 5 < nodeScore w 15 ∧ nodeScore w 11 < nodeScore w 36 ∧ nodeScore w 16 < nodeScore w 51 ∧ nodeScore w 20 < nodeScore w 55 ∧ nodeScore w 23 < nodeScore w 58 ∧ nodeScore w 25 < nodeScore w 59
  | 190 => nodeScore w 21 = nodeScore w 23 ∧ nodeScore w 42 < nodeScore w 44 ∧ nodeScore w 57 < nodeScore w 59 ∧ nodeScore w 67 < nodeScore w 69 ∧ nodeScore w 70 < nodeScore w 75 ∧ nodeScore w 72 < nodeScore w 77 ∧ nodeScore w 73 < nodeScore w 78
  | 191 => nodeScore w 21 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 6 ∧ nodeScore w 44 < nodeScore w 12 ∧ nodeScore w 59 < nodeScore w 17 ∧ nodeScore w 24 < nodeScore w 75 ∧ nodeScore w 26 < nodeScore w 77 ∧ nodeScore w 27 < nodeScore w 78
  | 192 => nodeScore w 24 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 6 ∧ nodeScore w 41 < nodeScore w 12 ∧ nodeScore w 56 < nodeScore w 17 ∧ nodeScore w 66 < nodeScore w 21 ∧ nodeScore w 26 < nodeScore w 71 ∧ nodeScore w 27 < nodeScore w 72
  | 193 => nodeScore w 26 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 6 ∧ nodeScore w 40 < nodeScore w 12 ∧ nodeScore w 55 < nodeScore w 17 ∧ nodeScore w 65 < nodeScore w 21 ∧ nodeScore w 68 < nodeScore w 24 ∧ nodeScore w 27 < nodeScore w 70
  | 194 => nodeScore w 26 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 5 ∧ nodeScore w 40 < nodeScore w 11 ∧ nodeScore w 55 < nodeScore w 16 ∧ nodeScore w 65 < nodeScore w 20 ∧ nodeScore w 68 < nodeScore w 23 ∧ nodeScore w 69 < nodeScore w 25
  | 195 => nodeScore w 35 = nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 59 ∧ nodeScore w 54 < nodeScore w 69 ∧ nodeScore w 55 < nodeScore w 75 ∧ nodeScore w 56 < nodeScore w 77 ∧ nodeScore w 57 < nodeScore w 78
  | 196 => nodeScore w 36 = nodeScore w 41 ∧ nodeScore w 20 < nodeScore w 15 ∧ nodeScore w 51 < nodeScore w 56 ∧ nodeScore w 55 < nodeScore w 66 ∧ nodeScore w 58 < nodeScore w 69 ∧ nodeScore w 59 < nodeScore w 71 ∧ nodeScore w 60 < nodeScore w 72
  | 197 => nodeScore w 37 = nodeScore w 40 ∧ nodeScore w 19 < nodeScore w 16 ∧ nodeScore w 52 < nodeScore w 55 ∧ nodeScore w 56 < nodeScore w 65 ∧ nodeScore w 59 < nodeScore w 68 ∧ nodeScore w 61 < nodeScore w 69 ∧ nodeScore w 62 < nodeScore w 70
  | 198 => nodeScore w 37 = nodeScore w 40 ∧ nodeScore w 16 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 52 ∧ nodeScore w 65 < nodeScore w 56 ∧ nodeScore w 68 < nodeScore w 59 ∧ nodeScore w 69 < nodeScore w 61 ∧ nodeScore w 70 < nodeScore w 62
  | 199 => nodeScore w 35 = nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 9 ∧ nodeScore w 44 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 69 ∧ nodeScore w 40 < nodeScore w 75 ∧ nodeScore w 41 < nodeScore w 77 ∧ nodeScore w 42 < nodeScore w 78
  | 200 => nodeScore w 36 = nodeScore w 56 ∧ nodeScore w 20 < nodeScore w 10 ∧ nodeScore w 41 < nodeScore w 31 ∧ nodeScore w 40 < nodeScore w 66 ∧ nodeScore w 43 < nodeScore w 69 ∧ nodeScore w 44 < nodeScore w 71 ∧ nodeScore w 45 < nodeScore w 72
  | 201 => nodeScore w 37 = nodeScore w 55 ∧ nodeScore w 19 < nodeScore w 11 ∧ nodeScore w 40 < nodeScore w 32 ∧ nodeScore w 41 < nodeScore w 65 ∧ nodeScore w 44 < nodeScore w 68 ∧ nodeScore w 46 < nodeScore w 69 ∧ nodeScore w 47 < nodeScore w 70
  | 202 => nodeScore w 37 = nodeScore w 55 ∧ nodeScore w 11 < nodeScore w 19 ∧ nodeScore w 32 < nodeScore w 40 ∧ nodeScore w 65 < nodeScore w 41 ∧ nodeScore w 68 < nodeScore w 44 ∧ nodeScore w 69 < nodeScore w 46 ∧ nodeScore w 70 < nodeScore w 47
  | 203 => nodeScore w 35 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 8 ∧ nodeScore w 44 < nodeScore w 29 ∧ nodeScore w 59 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 75 ∧ nodeScore w 37 < nodeScore w 77 ∧ nodeScore w 38 < nodeScore w 78
  | 204 => nodeScore w 40 = nodeScore w 56 ∧ nodeScore w 16 < nodeScore w 10 ∧ nodeScore w 37 < nodeScore w 31 ∧ nodeScore w 52 < nodeScore w 36 ∧ nodeScore w 43 < nodeScore w 59 ∧ nodeScore w 44 < nodeScore w 61 ∧ nodeScore w 45 < nodeScore w 62
  | 205 => nodeScore w 41 = nodeScore w 55 ∧ nodeScore w 15 < nodeScore w 11 ∧ nodeScore w 36 < nodeScore w 32 ∧ nodeScore w 51 < nodeScore w 37 ∧ nodeScore w 44 < nodeScore w 58 ∧ nodeScore w 46 < nodeScore w 59 ∧ nodeScore w 47 < nodeScore w 60
  | 206 => nodeScore w 41 = nodeScore w 55 ∧ nodeScore w 11 < nodeScore w 15 ∧ nodeScore w 32 < nodeScore w 36 ∧ nodeScore w 37 < nodeScore w 51 ∧ nodeScore w 58 < nodeScore w 44 ∧ nodeScore w 59 < nodeScore w 46 ∧ nodeScore w 60 < nodeScore w 47
  | 207 => nodeScore w 36 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 8 ∧ nodeScore w 41 < nodeScore w 29 ∧ nodeScore w 56 < nodeScore w 34 ∧ nodeScore w 66 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 71 ∧ nodeScore w 38 < nodeScore w 72
  | 208 => nodeScore w 40 = nodeScore w 59 ∧ nodeScore w 16 < nodeScore w 9 ∧ nodeScore w 37 < nodeScore w 30 ∧ nodeScore w 52 < nodeScore w 35 ∧ nodeScore w 56 < nodeScore w 39 ∧ nodeScore w 41 < nodeScore w 61 ∧ nodeScore w 42 < nodeScore w 62
  | 209 => nodeScore w 44 = nodeScore w 55 ∧ nodeScore w 14 < nodeScore w 11 ∧ nodeScore w 35 < nodeScore w 32 ∧ nodeScore w 50 < nodeScore w 37 ∧ nodeScore w 54 < nodeScore w 41 ∧ nodeScore w 46 < nodeScore w 56 ∧ nodeScore w 47 < nodeScore w 57
  | 210 => nodeScore w 44 = nodeScore w 55 ∧ nodeScore w 11 < nodeScore w 14 ∧ nodeScore w 32 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 50 ∧ nodeScore w 41 < nodeScore w 54 ∧ nodeScore w 56 < nodeScore w 46 ∧ nodeScore w 57 < nodeScore w 47
  | 211 => nodeScore w 37 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 8 ∧ nodeScore w 40 < nodeScore w 29 ∧ nodeScore w 55 < nodeScore w 34 ∧ nodeScore w 65 < nodeScore w 35 ∧ nodeScore w 68 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 70
  | 212 => nodeScore w 41 = nodeScore w 59 ∧ nodeScore w 15 < nodeScore w 9 ∧ nodeScore w 36 < nodeScore w 30 ∧ nodeScore w 51 < nodeScore w 35 ∧ nodeScore w 55 < nodeScore w 39 ∧ nodeScore w 58 < nodeScore w 40 ∧ nodeScore w 42 < nodeScore w 60
  | 213 => nodeScore w 44 = nodeScore w 56 ∧ nodeScore w 14 < nodeScore w 10 ∧ nodeScore w 35 < nodeScore w 31 ∧ nodeScore w 50 < nodeScore w 36 ∧ nodeScore w 54 < nodeScore w 40 ∧ nodeScore w 55 < nodeScore w 43 ∧ nodeScore w 45 < nodeScore w 57
  | 214 => nodeScore w 44 = nodeScore w 56 ∧ nodeScore w 10 < nodeScore w 14 ∧ nodeScore w 31 < nodeScore w 35 ∧ nodeScore w 36 < nodeScore w 50 ∧ nodeScore w 40 < nodeScore w 54 ∧ nodeScore w 43 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 45
  | 215 => nodeScore w 35 = nodeScore w 45 ∧ nodeScore w 24 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 60 ∧ nodeScore w 54 < nodeScore w 70 ∧ nodeScore w 55 < nodeScore w 76 ∧ nodeScore w 56 < nodeScore w 78 ∧ nodeScore w 57 < nodeScore w 79
  | 216 => nodeScore w 36 = nodeScore w 42 ∧ nodeScore w 21 < nodeScore w 15 ∧ nodeScore w 51 < nodeScore w 57 ∧ nodeScore w 55 < nodeScore w 67 ∧ nodeScore w 58 < nodeScore w 70 ∧ nodeScore w 59 < nodeScore w 72 ∧ nodeScore w 60 < nodeScore w 73
  | 217 => nodeScore w 38 = nodeScore w 40 ∧ nodeScore w 19 < nodeScore w 17 ∧ nodeScore w 53 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 65 ∧ nodeScore w 60 < nodeScore w 68 ∧ nodeScore w 62 < nodeScore w 69 ∧ nodeScore w 63 < nodeScore w 70
  | 218 => nodeScore w 38 = nodeScore w 40 ∧ nodeScore w 17 < nodeScore w 19 ∧ nodeScore w 55 < nodeScore w 53 ∧ nodeScore w 65 < nodeScore w 57 ∧ nodeScore w 68 < nodeScore w 60 ∧ nodeScore w 69 < nodeScore w 62 ∧ nodeScore w 70 < nodeScore w 63
  | 219 => nodeScore w 35 = nodeScore w 60 ∧ nodeScore w 24 < nodeScore w 9 ∧ nodeScore w 45 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 70 ∧ nodeScore w 40 < nodeScore w 76 ∧ nodeScore w 41 < nodeScore w 78 ∧ nodeScore w 42 < nodeScore w 79
  | 220 => nodeScore w 36 = nodeScore w 57 ∧ nodeScore w 21 < nodeScore w 10 ∧ nodeScore w 42 < nodeScore w 31 ∧ nodeScore w 40 < nodeScore w 67 ∧ nodeScore w 43 < nodeScore w 70 ∧ nodeScore w 44 < nodeScore w 72 ∧ nodeScore w 45 < nodeScore w 73
  | 221 => nodeScore w 38 = nodeScore w 55 ∧ nodeScore w 19 < nodeScore w 12 ∧ nodeScore w 40 < nodeScore w 33 ∧ nodeScore w 42 < nodeScore w 65 ∧ nodeScore w 45 < nodeScore w 68 ∧ nodeScore w 47 < nodeScore w 69 ∧ nodeScore w 48 < nodeScore w 70
  | 222 => nodeScore w 38 = nodeScore w 55 ∧ nodeScore w 12 < nodeScore w 19 ∧ nodeScore w 33 < nodeScore w 40 ∧ nodeScore w 65 < nodeScore w 42 ∧ nodeScore w 68 < nodeScore w 45 ∧ nodeScore w 69 < nodeScore w 47 ∧ nodeScore w 70 < nodeScore w 48
  | 223 => nodeScore w 35 = nodeScore w 70 ∧ nodeScore w 24 < nodeScore w 8 ∧ nodeScore w 45 < nodeScore w 29 ∧ nodeScore w 60 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 76 ∧ nodeScore w 37 < nodeScore w 78 ∧ nodeScore w 38 < nodeScore w 79
  | 224 => nodeScore w 40 = nodeScore w 57 ∧ nodeScore w 17 < nodeScore w 10 ∧ nodeScore w 38 < nodeScore w 31 ∧ nodeScore w 53 < nodeScore w 36 ∧ nodeScore w 43 < nodeScore w 60 ∧ nodeScore w 44 < nodeScore w 62 ∧ nodeScore w 45 < nodeScore w 63
  | 225 => nodeScore w 42 = nodeScore w 55 ∧ nodeScore w 15 < nodeScore w 12 ∧ nodeScore w 36 < nodeScore w 33 ∧ nodeScore w 51 < nodeScore w 38 ∧ nodeScore w 45 < nodeScore w 58 ∧ nodeScore w 47 < nodeScore w 59 ∧ nodeScore w 48 < nodeScore w 60
  | 226 => nodeScore w 42 = nodeScore w 55 ∧ nodeScore w 12 < nodeScore w 15 ∧ nodeScore w 33 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 51 ∧ nodeScore w 58 < nodeScore w 45 ∧ nodeScore w 59 < nodeScore w 47 ∧ nodeScore w 60 < nodeScore w 48
  | 227 => nodeScore w 36 = nodeScore w 70 ∧ nodeScore w 21 < nodeScore w 8 ∧ nodeScore w 42 < nodeScore w 29 ∧ nodeScore w 57 < nodeScore w 34 ∧ nodeScore w 67 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 72 ∧ nodeScore w 38 < nodeScore w 73
  | 228 => nodeScore w 40 = nodeScore w 60 ∧ nodeScore w 17 < nodeScore w 9 ∧ nodeScore w 38 < nodeScore w 30 ∧ nodeScore w 53 < nodeScore w 35 ∧ nodeScore w 57 < nodeScore w 39 ∧ nodeScore w 41 < nodeScore w 62 ∧ nodeScore w 42 < nodeScore w 63
  | 229 => nodeScore w 45 = nodeScore w 55 ∧ nodeScore w 14 < nodeScore w 12 ∧ nodeScore w 35 < nodeScore w 33 ∧ nodeScore w 50 < nodeScore w 38 ∧ nodeScore w 54 < nodeScore w 42 ∧ nodeScore w 47 < nodeScore w 56 ∧ nodeScore w 48 < nodeScore w 57
  | 230 => nodeScore w 45 = nodeScore w 55 ∧ nodeScore w 12 < nodeScore w 14 ∧ nodeScore w 33 < nodeScore w 35 ∧ nodeScore w 38 < nodeScore w 50 ∧ nodeScore w 42 < nodeScore w 54 ∧ nodeScore w 56 < nodeScore w 47 ∧ nodeScore w 57 < nodeScore w 48
  | 231 => nodeScore w 38 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 8 ∧ nodeScore w 40 < nodeScore w 29 ∧ nodeScore w 55 < nodeScore w 34 ∧ nodeScore w 65 < nodeScore w 35 ∧ nodeScore w 68 < nodeScore w 36 ∧ nodeScore w 69 < nodeScore w 37
  | 232 => nodeScore w 42 = nodeScore w 60 ∧ nodeScore w 15 < nodeScore w 9 ∧ nodeScore w 36 < nodeScore w 30 ∧ nodeScore w 51 < nodeScore w 35 ∧ nodeScore w 55 < nodeScore w 39 ∧ nodeScore w 58 < nodeScore w 40 ∧ nodeScore w 59 < nodeScore w 41
  | 233 => nodeScore w 45 = nodeScore w 57 ∧ nodeScore w 14 < nodeScore w 10 ∧ nodeScore w 35 < nodeScore w 31 ∧ nodeScore w 50 < nodeScore w 36 ∧ nodeScore w 54 < nodeScore w 40 ∧ nodeScore w 55 < nodeScore w 43 ∧ nodeScore w 56 < nodeScore w 44
  | 234 => nodeScore w 45 = nodeScore w 57 ∧ nodeScore w 10 < nodeScore w 14 ∧ nodeScore w 31 < nodeScore w 35 ∧ nodeScore w 36 < nodeScore w 50 ∧ nodeScore w 40 < nodeScore w 54 ∧ nodeScore w 43 < nodeScore w 55 ∧ nodeScore w 44 < nodeScore w 56
  | 235 => nodeScore w 35 = nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 14 ∧ nodeScore w 50 < nodeScore w 62 ∧ nodeScore w 54 < nodeScore w 72 ∧ nodeScore w 55 < nodeScore w 78 ∧ nodeScore w 56 < nodeScore w 81 ∧ nodeScore w 57 < nodeScore w 82
  | 236 => nodeScore w 37 = nodeScore w 42 ∧ nodeScore w 21 < nodeScore w 16 ∧ nodeScore w 52 < nodeScore w 57 ∧ nodeScore w 56 < nodeScore w 67 ∧ nodeScore w 59 < nodeScore w 70 ∧ nodeScore w 61 < nodeScore w 72 ∧ nodeScore w 62 < nodeScore w 73
  | 237 => nodeScore w 38 = nodeScore w 41 ∧ nodeScore w 20 < nodeScore w 17 ∧ nodeScore w 53 < nodeScore w 56 ∧ nodeScore w 57 < nodeScore w 66 ∧ nodeScore w 60 < nodeScore w 69 ∧ nodeScore w 62 < nodeScore w 71 ∧ nodeScore w 63 < nodeScore w 72
  | 238 => nodeScore w 38 = nodeScore w 41 ∧ nodeScore w 17 < nodeScore w 20 ∧ nodeScore w 56 < nodeScore w 53 ∧ nodeScore w 66 < nodeScore w 57 ∧ nodeScore w 69 < nodeScore w 60 ∧ nodeScore w 71 < nodeScore w 62 ∧ nodeScore w 72 < nodeScore w 63
  | 239 => nodeScore w 35 = nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 9 ∧ nodeScore w 47 < nodeScore w 30 ∧ nodeScore w 39 < nodeScore w 72 ∧ nodeScore w 40 < nodeScore w 78 ∧ nodeScore w 41 < nodeScore w 81 ∧ nodeScore w 42 < nodeScore w 82
  | 240 => nodeScore w 37 = nodeScore w 57 ∧ nodeScore w 21 < nodeScore w 11 ∧ nodeScore w 42 < nodeScore w 32 ∧ nodeScore w 41 < nodeScore w 67 ∧ nodeScore w 44 < nodeScore w 70 ∧ nodeScore w 46 < nodeScore w 72 ∧ nodeScore w 47 < nodeScore w 73
  | 241 => nodeScore w 38 = nodeScore w 56 ∧ nodeScore w 20 < nodeScore w 12 ∧ nodeScore w 41 < nodeScore w 33 ∧ nodeScore w 42 < nodeScore w 66 ∧ nodeScore w 45 < nodeScore w 69 ∧ nodeScore w 47 < nodeScore w 71 ∧ nodeScore w 48 < nodeScore w 72
  | 242 => nodeScore w 38 = nodeScore w 56 ∧ nodeScore w 12 < nodeScore w 20 ∧ nodeScore w 33 < nodeScore w 41 ∧ nodeScore w 66 < nodeScore w 42 ∧ nodeScore w 69 < nodeScore w 45 ∧ nodeScore w 71 < nodeScore w 47 ∧ nodeScore w 72 < nodeScore w 48
  | 243 => nodeScore w 35 = nodeScore w 72 ∧ nodeScore w 26 < nodeScore w 8 ∧ nodeScore w 47 < nodeScore w 29 ∧ nodeScore w 62 < nodeScore w 34 ∧ nodeScore w 36 < nodeScore w 78 ∧ nodeScore w 37 < nodeScore w 81 ∧ nodeScore w 38 < nodeScore w 82
  | 244 => nodeScore w 41 = nodeScore w 57 ∧ nodeScore w 17 < nodeScore w 11 ∧ nodeScore w 38 < nodeScore w 32 ∧ nodeScore w 53 < nodeScore w 37 ∧ nodeScore w 44 < nodeScore w 60 ∧ nodeScore w 46 < nodeScore w 62 ∧ nodeScore w 47 < nodeScore w 63
  | 245 => nodeScore w 42 = nodeScore w 56 ∧ nodeScore w 16 < nodeScore w 12 ∧ nodeScore w 37 < nodeScore w 33 ∧ nodeScore w 52 < nodeScore w 38 ∧ nodeScore w 45 < nodeScore w 59 ∧ nodeScore w 47 < nodeScore w 61 ∧ nodeScore w 48 < nodeScore w 62
  | 246 => nodeScore w 42 = nodeScore w 56 ∧ nodeScore w 12 < nodeScore w 16 ∧ nodeScore w 33 < nodeScore w 37 ∧ nodeScore w 38 < nodeScore w 52 ∧ nodeScore w 59 < nodeScore w 45 ∧ nodeScore w 61 < nodeScore w 47 ∧ nodeScore w 62 < nodeScore w 48
  | 247 => nodeScore w 37 = nodeScore w 72 ∧ nodeScore w 21 < nodeScore w 8 ∧ nodeScore w 42 < nodeScore w 29 ∧ nodeScore w 57 < nodeScore w 34 ∧ nodeScore w 67 < nodeScore w 35 ∧ nodeScore w 70 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 73
  | 248 => nodeScore w 41 = nodeScore w 62 ∧ nodeScore w 17 < nodeScore w 9 ∧ nodeScore w 38 < nodeScore w 30 ∧ nodeScore w 53 < nodeScore w 35 ∧ nodeScore w 57 < nodeScore w 39 ∧ nodeScore w 60 < nodeScore w 40 ∧ nodeScore w 42 < nodeScore w 63
  | 249 => nodeScore w 47 = nodeScore w 56 ∧ nodeScore w 14 < nodeScore w 12 ∧ nodeScore w 35 < nodeScore w 33 ∧ nodeScore w 50 < nodeScore w 38 ∧ nodeScore w 54 < nodeScore w 42 ∧ nodeScore w 55 < nodeScore w 45 ∧ nodeScore w 48 < nodeScore w 57
  | 250 => nodeScore w 47 = nodeScore w 56 ∧ nodeScore w 12 < nodeScore w 14 ∧ nodeScore w 33 < nodeScore w 35 ∧ nodeScore w 38 < nodeScore w 50 ∧ nodeScore w 42 < nodeScore w 54 ∧ nodeScore w 45 < nodeScore w 55 ∧ nodeScore w 57 < nodeScore w 48
  | 251 => nodeScore w 38 = nodeScore w 72 ∧ nodeScore w 20 < nodeScore w 8 ∧ nodeScore w 41 < nodeScore w 29 ∧ nodeScore w 56 < nodeScore w 34 ∧ nodeScore w 66 < nodeScore w 35 ∧ nodeScore w 69 < nodeScore w 36 ∧ nodeScore w 71 < nodeScore w 37
  | 252 => nodeScore w 42 = nodeScore w 62 ∧ nodeScore w 16 < nodeScore w 9 ∧ nodeScore w 37 < nodeScore w 30 ∧ nodeScore w 52 < nodeScore w 35 ∧ nodeScore w 56 < nodeScore w 39 ∧ nodeScore w 59 < nodeScore w 40 ∧ nodeScore w 61 < nodeScore w 41
  | 253 => nodeScore w 47 = nodeScore w 57 ∧ nodeScore w 14 < nodeScore w 11 ∧ nodeScore w 35 < nodeScore w 32 ∧ nodeScore w 50 < nodeScore w 37 ∧ nodeScore w 54 < nodeScore w 41 ∧ nodeScore w 55 < nodeScore w 44 ∧ nodeScore w 56 < nodeScore w 46
  | 254 => nodeScore w 47 = nodeScore w 57 ∧ nodeScore w 11 < nodeScore w 14 ∧ nodeScore w 32 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 50 ∧ nodeScore w 41 < nodeScore w 54 ∧ nodeScore w 44 < nodeScore w 55 ∧ nodeScore w 46 < nodeScore w 56
  | 255 => nodeScore w 36 = nodeScore w 47 ∧ nodeScore w 26 < nodeScore w 15 ∧ nodeScore w 51 < nodeScore w 62 ∧ nodeScore w 55 < nodeScore w 72 ∧ nodeScore w 58 < nodeScore w 78 ∧ nodeScore w 59 < nodeScore w 81 ∧ nodeScore w 60 < nodeScore w 82
  | 256 => nodeScore w 37 = nodeScore w 45 ∧ nodeScore w 24 < nodeScore w 16 ∧ nodeScore w 52 < nodeScore w 60 ∧ nodeScore w 56 < nodeScore w 70 ∧ nodeScore w 59 < nodeScore w 76 ∧ nodeScore w 61 < nodeScore w 78 ∧ nodeScore w 62 < nodeScore w 79
  | 257 => nodeScore w 38 = nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 17 ∧ nodeScore w 53 < nodeScore w 59 ∧ nodeScore w 57 < nodeScore w 69 ∧ nodeScore w 60 < nodeScore w 75 ∧ nodeScore w 62 < nodeScore w 77 ∧ nodeScore w 63 < nodeScore w 78
  | 258 => nodeScore w 38 = nodeScore w 44 ∧ nodeScore w 17 < nodeScore w 23 ∧ nodeScore w 59 < nodeScore w 53 ∧ nodeScore w 69 < nodeScore w 57 ∧ nodeScore w 75 < nodeScore w 60 ∧ nodeScore w 77 < nodeScore w 62 ∧ nodeScore w 78 < nodeScore w 63
  | 259 => nodeScore w 36 = nodeScore w 62 ∧ nodeScore w 26 < nodeScore w 10 ∧ nodeScore w 47 < nodeScore w 31 ∧ nodeScore w 40 < nodeScore w 72 ∧ nodeScore w 43 < nodeScore w 78 ∧ nodeScore w 44 < nodeScore w 81 ∧ nodeScore w 45 < nodeScore w 82
  | 260 => nodeScore w 37 = nodeScore w 60 ∧ nodeScore w 24 < nodeScore w 11 ∧ nodeScore w 45 < nodeScore w 32 ∧ nodeScore w 41 < nodeScore w 70 ∧ nodeScore w 44 < nodeScore w 76 ∧ nodeScore w 46 < nodeScore w 78 ∧ nodeScore w 47 < nodeScore w 79
  | 261 => nodeScore w 38 = nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 12 ∧ nodeScore w 44 < nodeScore w 33 ∧ nodeScore w 42 < nodeScore w 69 ∧ nodeScore w 45 < nodeScore w 75 ∧ nodeScore w 47 < nodeScore w 77 ∧ nodeScore w 48 < nodeScore w 78
  | 262 => nodeScore w 38 = nodeScore w 59 ∧ nodeScore w 12 < nodeScore w 23 ∧ nodeScore w 33 < nodeScore w 44 ∧ nodeScore w 69 < nodeScore w 42 ∧ nodeScore w 75 < nodeScore w 45 ∧ nodeScore w 77 < nodeScore w 47 ∧ nodeScore w 78 < nodeScore w 48
  | 263 => nodeScore w 36 = nodeScore w 78 ∧ nodeScore w 26 < nodeScore w 8 ∧ nodeScore w 47 < nodeScore w 29 ∧ nodeScore w 62 < nodeScore w 34 ∧ nodeScore w 72 < nodeScore w 35 ∧ nodeScore w 37 < nodeScore w 81 ∧ nodeScore w 38 < nodeScore w 82
  | 264 => nodeScore w 44 = nodeScore w 60 ∧ nodeScore w 17 < nodeScore w 11 ∧ nodeScore w 38 < nodeScore w 32 ∧ nodeScore w 53 < nodeScore w 37 ∧ nodeScore w 57 < nodeScore w 41 ∧ nodeScore w 46 < nodeScore w 62 ∧ nodeScore w 47 < nodeScore w 63
  | 265 => nodeScore w 45 = nodeScore w 59 ∧ nodeScore w 16 < nodeScore w 12 ∧ nodeScore w 37 < nodeScore w 33 ∧ nodeScore w 52 < nodeScore w 38 ∧ nodeScore w 56 < nodeScore w 42 ∧ nodeScore w 47 < nodeScore w 61 ∧ nodeScore w 48 < nodeScore w 62
  | 266 => nodeScore w 45 = nodeScore w 59 ∧ nodeScore w 12 < nodeScore w 16 ∧ nodeScore w 33 < nodeScore w 37 ∧ nodeScore w 38 < nodeScore w 52 ∧ nodeScore w 42 < nodeScore w 56 ∧ nodeScore w 61 < nodeScore w 47 ∧ nodeScore w 62 < nodeScore w 48
  | 267 => nodeScore w 37 = nodeScore w 78 ∧ nodeScore w 24 < nodeScore w 8 ∧ nodeScore w 45 < nodeScore w 29 ∧ nodeScore w 60 < nodeScore w 34 ∧ nodeScore w 70 < nodeScore w 35 ∧ nodeScore w 76 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 79
  | 268 => nodeScore w 44 = nodeScore w 62 ∧ nodeScore w 17 < nodeScore w 10 ∧ nodeScore w 38 < nodeScore w 31 ∧ nodeScore w 53 < nodeScore w 36 ∧ nodeScore w 57 < nodeScore w 40 ∧ nodeScore w 60 < nodeScore w 43 ∧ nodeScore w 45 < nodeScore w 63
  | 269 => nodeScore w 47 = nodeScore w 59 ∧ nodeScore w 15 < nodeScore w 12 ∧ nodeScore w 36 < nodeScore w 33 ∧ nodeScore w 51 < nodeScore w 38 ∧ nodeScore w 55 < nodeScore w 42 ∧ nodeScore w 58 < nodeScore w 45 ∧ nodeScore w 48 < nodeScore w 60
  | 270 => nodeScore w 47 = nodeScore w 59 ∧ nodeScore w 12 < nodeScore w 15 ∧ nodeScore w 33 < nodeScore w 36 ∧ nodeScore w 38 < nodeScore w 51 ∧ nodeScore w 42 < nodeScore w 55 ∧ nodeScore w 45 < nodeScore w 58 ∧ nodeScore w 60 < nodeScore w 48
  | 271 => nodeScore w 38 = nodeScore w 78 ∧ nodeScore w 23 < nodeScore w 8 ∧ nodeScore w 44 < nodeScore w 29 ∧ nodeScore w 59 < nodeScore w 34 ∧ nodeScore w 69 < nodeScore w 35 ∧ nodeScore w 75 < nodeScore w 36 ∧ nodeScore w 77 < nodeScore w 37
  | 272 => nodeScore w 45 = nodeScore w 62 ∧ nodeScore w 16 < nodeScore w 10 ∧ nodeScore w 37 < nodeScore w 31 ∧ nodeScore w 52 < nodeScore w 36 ∧ nodeScore w 56 < nodeScore w 40 ∧ nodeScore w 59 < nodeScore w 43 ∧ nodeScore w 61 < nodeScore w 44
  | 273 => nodeScore w 47 = nodeScore w 60 ∧ nodeScore w 15 < nodeScore w 11 ∧ nodeScore w 36 < nodeScore w 32 ∧ nodeScore w 51 < nodeScore w 37 ∧ nodeScore w 55 < nodeScore w 41 ∧ nodeScore w 58 < nodeScore w 44 ∧ nodeScore w 59 < nodeScore w 46
  | 274 => nodeScore w 47 = nodeScore w 60 ∧ nodeScore w 11 < nodeScore w 15 ∧ nodeScore w 32 < nodeScore w 36 ∧ nodeScore w 37 < nodeScore w 51 ∧ nodeScore w 41 < nodeScore w 55 ∧ nodeScore w 44 < nodeScore w 58 ∧ nodeScore w 46 < nodeScore w 59
  | 275 => nodeScore w 42 = nodeScore w 44 ∧ nodeScore w 23 < nodeScore w 21 ∧ nodeScore w 57 < nodeScore w 59 ∧ nodeScore w 67 < nodeScore w 69 ∧ nodeScore w 70 < nodeScore w 75 ∧ nodeScore w 72 < nodeScore w 77 ∧ nodeScore w 73 < nodeScore w 78
  | 276 => nodeScore w 42 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 12 ∧ nodeScore w 44 < nodeScore w 33 ∧ nodeScore w 59 < nodeScore w 38 ∧ nodeScore w 45 < nodeScore w 75 ∧ nodeScore w 47 < nodeScore w 77 ∧ nodeScore w 48 < nodeScore w 78
  | 277 => nodeScore w 45 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 12 ∧ nodeScore w 41 < nodeScore w 33 ∧ nodeScore w 56 < nodeScore w 38 ∧ nodeScore w 66 < nodeScore w 42 ∧ nodeScore w 47 < nodeScore w 71 ∧ nodeScore w 48 < nodeScore w 72
  | 278 => nodeScore w 47 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 12 ∧ nodeScore w 40 < nodeScore w 33 ∧ nodeScore w 55 < nodeScore w 38 ∧ nodeScore w 65 < nodeScore w 42 ∧ nodeScore w 68 < nodeScore w 45 ∧ nodeScore w 48 < nodeScore w 70
  | 279 => nodeScore w 47 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 11 ∧ nodeScore w 40 < nodeScore w 32 ∧ nodeScore w 55 < nodeScore w 37 ∧ nodeScore w 65 < nodeScore w 41 ∧ nodeScore w 68 < nodeScore w 44 ∧ nodeScore w 69 < nodeScore w 46
  | 280 => nodeScore w 57 = nodeScore w 59 ∧ nodeScore w 23 < nodeScore w 21 ∧ nodeScore w 44 < nodeScore w 42 ∧ nodeScore w 67 < nodeScore w 69 ∧ nodeScore w 70 < nodeScore w 75 ∧ nodeScore w 72 < nodeScore w 77 ∧ nodeScore w 73 < nodeScore w 78
  | 281 => nodeScore w 57 = nodeScore w 69 ∧ nodeScore w 23 < nodeScore w 17 ∧ nodeScore w 44 < nodeScore w 38 ∧ nodeScore w 59 < nodeScore w 53 ∧ nodeScore w 60 < nodeScore w 75 ∧ nodeScore w 62 < nodeScore w 77 ∧ nodeScore w 63 < nodeScore w 78
  | 282 => nodeScore w 60 = nodeScore w 69 ∧ nodeScore w 20 < nodeScore w 17 ∧ nodeScore w 41 < nodeScore w 38 ∧ nodeScore w 56 < nodeScore w 53 ∧ nodeScore w 66 < nodeScore w 57 ∧ nodeScore w 62 < nodeScore w 71 ∧ nodeScore w 63 < nodeScore w 72
  | 283 => nodeScore w 62 = nodeScore w 69 ∧ nodeScore w 19 < nodeScore w 17 ∧ nodeScore w 40 < nodeScore w 38 ∧ nodeScore w 55 < nodeScore w 53 ∧ nodeScore w 65 < nodeScore w 57 ∧ nodeScore w 68 < nodeScore w 60 ∧ nodeScore w 63 < nodeScore w 70
  | 284 => nodeScore w 62 = nodeScore w 70 ∧ nodeScore w 19 < nodeScore w 16 ∧ nodeScore w 40 < nodeScore w 37 ∧ nodeScore w 55 < nodeScore w 52 ∧ nodeScore w 65 < nodeScore w 56 ∧ nodeScore w 68 < nodeScore w 59 ∧ nodeScore w 69 < nodeScore w 61
  | _ => False

def SoundChoices (w : EdgeWeights) (P : Nat → Prop) : Prop := ∀ j, P j → OptionHolds w j

private theorem valid22 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause22 P := by
  intro p30
  have w30 := sound 30 p30
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 23 := (w30.1).le
      _ < nodeScore w 10 := (basis 90)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid23 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause23 P := by
  intro p31
  have w31 := sound 31 p31
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 < nodeScore w 56 := (w31.2.2.1)
      _ < nodeScore w 37 := (basis 307)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid24 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause24 P := by
  intro p32
  have w32 := sound 32 p32
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 19 := (w32.1).le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 11 := (basis 108)
  exact (lt_irrefl _ cycle)

private theorem valid25 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause25 P := by
  intro p33
  have w33 := sound 33 p33
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 19 := (w33.1).le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 11 := (basis 108)
  exact (lt_irrefl _ cycle)

private theorem valid26 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause26 P := by
  intro p34
  have w34 := sound 34 p34
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 44 := (w34.1).le
      _ < nodeScore w 10 := (basis 204)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid27 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause27 P := by
  intro p35
  have w35 := sound 35 p35
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 41 := (w35.1).le
      _ < nodeScore w 11 := (basis 222)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid28 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause28 P := by
  intro p36
  have w36 := sound 36 p36
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 < nodeScore w 55 := (w36.2.2.1)
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 16 := (basis 302)
  exact (lt_irrefl _ cycle)

private theorem valid29 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause29 P := by
  intro p37
  have w37 := sound 37 p37
  have cycle : nodeScore w 5 < nodeScore w 5 := by
    calc
      nodeScore w 5 < nodeScore w 19 := (w37.2.1)
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 5 := (basis 103)
  exact (lt_irrefl _ cycle)

private theorem valid30 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause30 P := by
  intro p110
  have w110 := sound 110 p110
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 < nodeScore w 44 := (w110.2.1)
      _ < nodeScore w 36 := (basis 213)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid31 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause31 P := by
  intro p111
  have w111 := sound 111 p111
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 20 := (w111.1).le
      _ < nodeScore w 16 := (basis 112)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid32 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause32 P := by
  intro p112
  have w112 := sound 112 p112
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 19 := (w112.1).le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 16 := (basis 112)
  exact (lt_irrefl _ cycle)

private theorem valid33 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause33 P := by
  intro p113
  have w113 := sound 113 p113
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 19 := (w113.1).le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 16 := (basis 112)
  exact (lt_irrefl _ cycle)

private theorem valid34 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause34 P := by
  intro p114
  have w114 := sound 114 p114
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 59 := (w114.1).le
      _ < nodeScore w 15 := (basis 288)
      _ < nodeScore w 14 := (basis 57)
  exact (lt_irrefl _ cycle)

private theorem valid35 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause35 P := by
  intro p115
  have w115 := sound 115 p115
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 56 := (w115.1).le
      _ < nodeScore w 16 := (basis 302)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid36 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause36 P := by
  intro p116
  have w116 := sound 116 p116
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 55 := (w116.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 16 := (basis 302)
  exact (lt_irrefl _ cycle)

private theorem valid37 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause37 P := by
  intro p117
  have w117 := sound 117 p117
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 55 := (w117.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 16 := (basis 302)
  exact (lt_irrefl _ cycle)

private theorem valid38 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause38 P := by
  intro p120
  have w120 := sound 120 p120
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 55 := (w120.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 20 := (basis 353)
  exact (lt_irrefl _ cycle)

private theorem valid39 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause39 P := by
  intro p121
  have w121 := sound 121 p121
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 55 := (w121.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 20 := (basis 353)
  exact (lt_irrefl _ cycle)

private theorem valid40 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause40 P := by
  intro p128
  have w128 := sound 128 p128
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 56 := (w128.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 23 := (basis 403)
  exact (lt_irrefl _ cycle)

private theorem valid41 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause41 P := by
  intro p129
  have w129 := sound 129 p129
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 56 := (w129.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 23 := (basis 403)
  exact (lt_irrefl _ cycle)

private theorem valid42 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause42 P := by
  intro p40
  have w40 := sound 40 p40
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 40 := (w40.1).le
      _ < nodeScore w 41 := (basis 197)
      _ < nodeScore w 20 := (basis 352)
  exact (lt_irrefl _ cycle)

private theorem valid43 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause43 P := by
  intro p41
  have w41 := sound 41 p41
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 40 := (w41.1).le
      _ < nodeScore w 41 := (basis 197)
      _ < nodeScore w 20 := (basis 352)
  exact (lt_irrefl _ cycle)

private theorem valid44 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause44 P := by
  intro p90
  have w90 := sound 90 p90
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 26 := (w90.1).le
      _ < nodeScore w 11 := (basis 111)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid45 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause45 P := by
  intro p91
  have w91 := sound 91 p91
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 24 := (w91.1).le
      _ < nodeScore w 12 := (basis 129)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid46 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause46 P := by
  intro p92
  have w92 := sound 92 p92
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 23 := (w92.1).le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 12 := (basis 129)
  exact (lt_irrefl _ cycle)

private theorem valid47 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause47 P := by
  intro p93
  have w93 := sound 93 p93
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 23 := (w93.1).le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 12 := (basis 129)
  exact (lt_irrefl _ cycle)

private theorem valid48 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause48 P := by
  intro p94
  have w94 := sound 94 p94
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 47 := (w94.1).le
      _ < nodeScore w 11 := (basis 225)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid49 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause49 P := by
  intro p95
  have w95 := sound 95 p95
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 45 := (w95.1).le
      _ < nodeScore w 12 := (basis 244)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid50 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause50 P := by
  intro p96
  have w96 := sound 96 p96
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 44 := (w96.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 12 := (basis 244)
  exact (lt_irrefl _ cycle)

private theorem valid51 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause51 P := by
  intro p97
  have w97 := sound 97 p97
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 44 := (w97.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 12 := (basis 244)
  exact (lt_irrefl _ cycle)

private theorem valid52 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause52 P := by
  intro p100
  have w100 := sound 100 p100
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 44 := (w100.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid53 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause53 P := by
  intro p101
  have w101 := sound 101 p101
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 44 := (w101.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid54 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause54 P := by
  intro p104
  have w104 := sound 104 p104
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 44 := (w104.1).le
      _ < nodeScore w 47 := (basis 239)
      _ < nodeScore w 26 := (basis 465)
  exact (lt_irrefl _ cycle)

private theorem valid55 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause55 P := by
  intro p105
  have w105 := sound 105 p105
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 44 := (w105.1).le
      _ < nodeScore w 47 := (basis 239)
      _ < nodeScore w 26 := (basis 465)
  exact (lt_irrefl _ cycle)

private theorem valid56 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause56 P := by
  intro p108
  have w108 := sound 108 p108
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 45 := (w108.1).le
      _ < nodeScore w 47 := (basis 256)
      _ < nodeScore w 26 := (basis 465)
  exact (lt_irrefl _ cycle)

private theorem valid57 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause57 P := by
  intro p109
  have w109 := sound 109 p109
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 45 := (w109.1).le
      _ < nodeScore w 47 := (basis 256)
      _ < nodeScore w 26 := (basis 465)
  exact (lt_irrefl _ cycle)

private theorem valid58 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause58 P := by
  intro p44
  have w44 := sound 44 p44
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 40 := (w44.1).le
      _ < nodeScore w 44 := (basis 215)
      _ < nodeScore w 23 := (basis 402)
  exact (lt_irrefl _ cycle)

private theorem valid59 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause59 P := by
  intro p45
  have w45 := sound 45 p45
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 40 := (w45.1).le
      _ < nodeScore w 44 := (basis 215)
      _ < nodeScore w 23 := (basis 402)
  exact (lt_irrefl _ cycle)

private theorem valid60 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause60 P := by
  intro p170
  have w170 := sound 170 p170
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 26 := (w170.1).le
      _ < nodeScore w 16 := (basis 115)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid61 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause61 P := by
  intro p171
  have w171 := sound 171 p171
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 24 := (w171.1).le
      _ < nodeScore w 17 := (basis 132)
      _ < nodeScore w 16 := (basis 62)
  exact (lt_irrefl _ cycle)

private theorem valid62 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause62 P := by
  intro p172
  have w172 := sound 172 p172
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 23 := (w172.1).le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 17 := (basis 132)
  exact (lt_irrefl _ cycle)

private theorem valid63 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause63 P := by
  intro p173
  have w173 := sound 173 p173
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 23 := (w173.1).le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 17 := (basis 132)
  exact (lt_irrefl _ cycle)

private theorem valid64 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause64 P := by
  intro p174
  have w174 := sound 174 p174
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 62 := (w174.1).le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid65 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause65 P := by
  intro p175
  have w175 := sound 175 p175
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 60 := (w175.1).le
      _ < nodeScore w 17 := (basis 320)
      _ < nodeScore w 16 := (basis 62)
  exact (lt_irrefl _ cycle)

private theorem valid66 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause66 P := by
  intro p176
  have w176 := sound 176 p176
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 59 := (w176.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 17 := (basis 320)
  exact (lt_irrefl _ cycle)

private theorem valid67 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause67 P := by
  intro p177
  have w177 := sound 177 p177
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 59 := (w177.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 17 := (basis 320)
  exact (lt_irrefl _ cycle)

private theorem valid68 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause68 P := by
  intro p180
  have w180 := sound 180 p180
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 59 := (w180.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 24 := (basis 424)
  exact (lt_irrefl _ cycle)

private theorem valid69 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause69 P := by
  intro p181
  have w181 := sound 181 p181
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 59 := (w181.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 24 := (basis 424)
  exact (lt_irrefl _ cycle)

private theorem valid70 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause70 P := by
  intro p184
  have w184 := sound 184 p184
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 59 := (w184.1).le
      _ < nodeScore w 62 := (basis 315)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid71 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause71 P := by
  intro p185
  have w185 := sound 185 p185
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 59 := (w185.1).le
      _ < nodeScore w 62 := (basis 315)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid72 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause72 P := by
  intro p188
  have w188 := sound 188 p188
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 60 := (w188.1).le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid73 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause73 P := by
  intro p189
  have w189 := sound 189 p189
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 60 := (w189.1).le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid74 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause74 P := by
  intro p48
  have w48 := sound 48 p48
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 41 := (w48.1).le
      _ < nodeScore w 44 := (basis 235)
      _ < nodeScore w 23 := (basis 402)
  exact (lt_irrefl _ cycle)

private theorem valid75 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause75 P := by
  intro p49
  have w49 := sound 49 p49
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 41 := (w49.1).le
      _ < nodeScore w 44 := (basis 235)
      _ < nodeScore w 23 := (basis 402)
  exact (lt_irrefl _ cycle)

private theorem valid76 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause76 P := by
  intro p195
  have w195 := sound 195 p195
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 44 := (w195.1).le
      _ < nodeScore w 36 := (basis 213)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid77 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause77 P := by
  intro p196
  have w196 := sound 196 p196
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 41 := (w196.1).le
      _ < nodeScore w 37 := (basis 231)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid78 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause78 P := by
  intro p197
  have w197 := sound 197 p197
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 40 := (w197.1).le
      _ < nodeScore w 41 := (basis 197)
      _ < nodeScore w 37 := (basis 231)
  exact (lt_irrefl _ cycle)

private theorem valid79 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause79 P := by
  intro p198
  have w198 := sound 198 p198
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 40 := (w198.1).le
      _ < nodeScore w 41 := (basis 197)
      _ < nodeScore w 37 := (basis 231)
  exact (lt_irrefl _ cycle)

private theorem valid80 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause80 P := by
  intro p199
  have w199 := sound 199 p199
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 59 := (w199.1).le
      _ < nodeScore w 36 := (basis 293)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid81 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause81 P := by
  intro p200
  have w200 := sound 200 p200
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 56 := (w200.1).le
      _ < nodeScore w 37 := (basis 307)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid82 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause82 P := by
  intro p201
  have w201 := sound 201 p201
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 55 := (w201.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 37 := (basis 307)
  exact (lt_irrefl _ cycle)

private theorem valid83 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause83 P := by
  intro p202
  have w202 := sound 202 p202
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 55 := (w202.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 37 := (basis 307)
  exact (lt_irrefl _ cycle)

private theorem valid84 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause84 P := by
  intro p50
  have w50 := sound 50 p50
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 24 := (w50.1).le
      _ < nodeScore w 10 := (basis 91)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid85 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause85 P := by
  intro p54
  have w54 := sound 54 p54
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 45 := (w54.1).le
      _ < nodeScore w 10 := (basis 205)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid86 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause86 P := by
  intro p55
  have w55 := sound 55 p55
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 42 := (w55.1).le
      _ < nodeScore w 12 := (basis 243)
      _ < nodeScore w 10 := (basis 40)
  exact (lt_irrefl _ cycle)

private theorem valid87 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause87 P := by
  intro p56
  have w56 := sound 56 p56
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 < nodeScore w 55 := (w56.2.2.1)
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid88 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause88 P := by
  intro p57
  have w57 := sound 57 p57
  have cycle : nodeScore w 6 < nodeScore w 6 := by
    calc
      nodeScore w 6 < nodeScore w 19 := (w57.2.1)
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 6 := (basis 124)
  exact (lt_irrefl _ cycle)

private theorem valid89 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause89 P := by
  intro p64
  have w64 := sound 64 p64
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 40 := (w64.1).le
      _ < nodeScore w 45 := (basis 216)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid90 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause90 P := by
  intro p65
  have w65 := sound 65 p65
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 40 := (w65.1).le
      _ < nodeScore w 45 := (basis 216)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid91 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause91 P := by
  intro p235
  have w235 := sound 235 p235
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 47 := (w235.1).le
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid92 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause92 P := by
  intro p236
  have w236 := sound 236 p236
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 42 := (w236.1).le
      _ < nodeScore w 38 := (basis 250)
      _ < nodeScore w 37 := (basis 181)
  exact (lt_irrefl _ cycle)

private theorem valid93 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause93 P := by
  intro p237
  have w237 := sound 237 p237
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 41 := (w237.1).le
      _ < nodeScore w 42 := (basis 199)
      _ < nodeScore w 38 := (basis 250)
  exact (lt_irrefl _ cycle)

private theorem valid94 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause94 P := by
  intro p238
  have w238 := sound 238 p238
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 41 := (w238.1).le
      _ < nodeScore w 42 := (basis 199)
      _ < nodeScore w 38 := (basis 250)
  exact (lt_irrefl _ cycle)

private theorem valid95 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause95 P := by
  intro p240
  have w240 := sound 240 p240
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 57 := (w240.1).le
      _ < nodeScore w 38 := (basis 323)
      _ < nodeScore w 37 := (basis 181)
  exact (lt_irrefl _ cycle)

private theorem valid96 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause96 P := by
  intro p68
  have w68 := sound 68 p68
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 42 := (w68.1).le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid97 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause97 P := by
  intro p69
  have w69 := sound 69 p69
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 42 := (w69.1).le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid98 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause98 P := by
  intro p71
  have w71 := sound 71 p71
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 21 := (w71.1).le
      _ < nodeScore w 12 := (basis 128)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid99 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause99 P := by
  intro p74
  have w74 := sound 74 p74
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 47 := (w74.1).le
      _ < nodeScore w 11 := (basis 225)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid100 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause100 P := by
  intro p75
  have w75 := sound 75 p75
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 42 := (w75.1).le
      _ < nodeScore w 12 := (basis 243)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid101 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause101 P := by
  intro p76
  have w76 := sound 76 p76
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 < nodeScore w 56 := (w76.2.2.1)
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid102 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause102 P := by
  intro p77
  have w77 := sound 77 p77
  have cycle : nodeScore w 6 < nodeScore w 6 := by
    calc
      nodeScore w 6 < nodeScore w 20 := (w77.2.1)
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 6 := (basis 124)
  exact (lt_irrefl _ cycle)

private theorem valid103 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause103 P := by
  intro p80
  have w80 := sound 80 p80
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 41 := (w80.1).le
      _ < nodeScore w 42 := (basis 199)
      _ < nodeScore w 21 := (basis 370)
  exact (lt_irrefl _ cycle)

private theorem valid104 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause104 P := by
  intro p81
  have w81 := sound 81 p81
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 41 := (w81.1).le
      _ < nodeScore w 42 := (basis 199)
      _ < nodeScore w 21 := (basis 370)
  exact (lt_irrefl _ cycle)

private theorem valid105 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause105 P := by
  intro p85
  have w85 := sound 85 p85
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 < nodeScore w 40 := (w85.2.2.2.2.2.1)
      _ < nodeScore w 45 := (basis 216)
      _ < nodeScore w 24 := (basis 423)
  exact (lt_irrefl _ cycle)

private theorem valid106 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause106 P := by
  intro p124
  have w124 := sound 124 p124
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 55 := (w124.1).le
      _ < nodeScore w 59 := (basis 295)
      _ < nodeScore w 23 := (basis 403)
  exact (lt_irrefl _ cycle)

private theorem valid107 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause107 P := by
  intro p125
  have w125 := sound 125 p125
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 55 := (w125.1).le
      _ < nodeScore w 59 := (basis 295)
      _ < nodeScore w 23 := (basis 403)
  exact (lt_irrefl _ cycle)

private theorem valid108 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause108 P := by
  intro p130
  have w130 := sound 130 p130
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 < nodeScore w 45 := (w130.2.1)
      _ < nodeScore w 36 := (basis 214)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid109 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause109 P := by
  intro p131
  have w131 := sound 131 p131
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 21 := (w131.1).le
      _ < nodeScore w 17 := (basis 131)
      _ < nodeScore w 15 := (basis 61)
  exact (lt_irrefl _ cycle)

private theorem valid110 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause110 P := by
  intro p132
  have w132 := sound 132 p132
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 19 := (w132.1).le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid111 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause111 P := by
  intro p133
  have w133 := sound 133 p133
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 19 := (w133.1).le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid112 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause112 P := by
  intro p134
  have w134 := sound 134 p134
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 60 := (w134.1).le
      _ < nodeScore w 15 := (basis 289)
      _ < nodeScore w 14 := (basis 57)
  exact (lt_irrefl _ cycle)

private theorem valid113 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause113 P := by
  intro p135
  have w135 := sound 135 p135
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 57 := (w135.1).le
      _ < nodeScore w 17 := (basis 319)
      _ < nodeScore w 15 := (basis 61)
  exact (lt_irrefl _ cycle)

private theorem valid114 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause114 P := by
  intro p136
  have w136 := sound 136 p136
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 55 := (w136.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid115 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause115 P := by
  intro p137
  have w137 := sound 137 p137
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 55 := (w137.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid116 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause116 P := by
  intro p140
  have w140 := sound 140 p140
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 55 := (w140.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 21 := (basis 371)
  exact (lt_irrefl _ cycle)

private theorem valid117 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause117 P := by
  intro p141
  have w141 := sound 141 p141
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 55 := (w141.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 21 := (basis 371)
  exact (lt_irrefl _ cycle)

private theorem valid118 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause118 P := by
  intro p215
  have w215 := sound 215 p215
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 45 := (w215.1).le
      _ < nodeScore w 36 := (basis 214)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid119 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause119 P := by
  intro p216
  have w216 := sound 216 p216
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 42 := (w216.1).le
      _ < nodeScore w 38 := (basis 250)
      _ < nodeScore w 36 := (basis 180)
  exact (lt_irrefl _ cycle)

private theorem valid120 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause120 P := by
  intro p217
  have w217 := sound 217 p217
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 40 := (w217.1).le
      _ < nodeScore w 42 := (basis 198)
      _ < nodeScore w 38 := (basis 250)
  exact (lt_irrefl _ cycle)

private theorem valid121 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause121 P := by
  intro p218
  have w218 := sound 218 p218
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 40 := (w218.1).le
      _ < nodeScore w 42 := (basis 198)
      _ < nodeScore w 38 := (basis 250)
  exact (lt_irrefl _ cycle)

private theorem valid122 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause122 P := by
  intro p219
  have w219 := sound 219 p219
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 60 := (w219.1).le
      _ < nodeScore w 36 := (basis 294)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid123 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause123 P := by
  intro p148
  have w148 := sound 148 p148
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 57 := (w148.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 24 := (basis 424)
  exact (lt_irrefl _ cycle)

private theorem valid124 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause124 P := by
  intro p149
  have w149 := sound 149 p149
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 57 := (w149.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 24 := (basis 424)
  exact (lt_irrefl _ cycle)

private theorem valid125 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause125 P := by
  intro p52
  have w52 := sound 52 p52
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 19 := (w52.1).le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid126 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause126 P := by
  intro p53
  have w53 := sound 53 p53
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 19 := (w53.1).le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid127 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause127 P := by
  intro p221
  have w221 := sound 221 p221
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 55 := (w221.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 38 := (basis 323)
  exact (lt_irrefl _ cycle)

private theorem valid128 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause128 P := by
  intro p222
  have w222 := sound 222 p222
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 55 := (w222.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 38 := (basis 323)
  exact (lt_irrefl _ cycle)

private theorem valid129 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause129 P := by
  intro p241
  have w241 := sound 241 p241
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 56 := (w241.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 38 := (basis 323)
  exact (lt_irrefl _ cycle)

private theorem valid130 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause130 P := by
  intro p242
  have w242 := sound 242 p242
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 56 := (w242.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 38 := (basis 323)
  exact (lt_irrefl _ cycle)

private theorem valid131 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause131 P := by
  intro p255
  have w255 := sound 255 p255
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 47 := (w255.1).le
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid132 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause132 P := by
  intro p256
  have w256 := sound 256 p256
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 45 := (w256.1).le
      _ < nodeScore w 38 := (basis 251)
      _ < nodeScore w 37 := (basis 181)
  exact (lt_irrefl _ cycle)

private theorem valid133 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause133 P := by
  intro p257
  have w257 := sound 257 p257
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 44 := (w257.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 38 := (basis 251)
  exact (lt_irrefl _ cycle)

private theorem valid134 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause134 P := by
  intro p258
  have w258 := sound 258 p258
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 44 := (w258.1).le
      _ < nodeScore w 45 := (basis 219)
      _ < nodeScore w 38 := (basis 251)
  exact (lt_irrefl _ cycle)

private theorem valid135 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause135 P := by
  intro p259
  have w259 := sound 259 p259
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 62 := (w259.1).le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid136 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause136 P := by
  intro p260
  have w260 := sound 260 p260
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 60 := (w260.1).le
      _ < nodeScore w 38 := (basis 324)
      _ < nodeScore w 37 := (basis 181)
  exact (lt_irrefl _ cycle)

private theorem valid137 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause137 P := by
  intro p261
  have w261 := sound 261 p261
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 59 := (w261.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 38 := (basis 324)
  exact (lt_irrefl _ cycle)

private theorem valid138 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause138 P := by
  intro p262
  have w262 := sound 262 p262
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 59 := (w262.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 38 := (basis 324)
  exact (lt_irrefl _ cycle)

private theorem valid139 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause139 P := by
  intro p150
  have w150 := sound 150 p150
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 26 := (w150.1).le
      _ < nodeScore w 16 := (basis 115)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid140 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause140 P := by
  intro p151
  have w151 := sound 151 p151
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 < nodeScore w 42 := (w151.2.1)
      _ < nodeScore w 38 := (basis 250)
      _ < nodeScore w 37 := (basis 181)
  exact (lt_irrefl _ cycle)

private theorem valid141 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause141 P := by
  intro p154
  have w154 := sound 154 p154
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 62 := (w154.1).le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid142 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause142 P := by
  intro p156
  have w156 := sound 156 p156
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 56 := (w156.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid143 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause143 P := by
  intro p157
  have w157 := sound 157 p157
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 56 := (w157.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 17 := (basis 319)
  exact (lt_irrefl _ cycle)

private theorem valid144 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause144 P := by
  intro p160
  have w160 := sound 160 p160
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 56 := (w160.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 21 := (basis 371)
  exact (lt_irrefl _ cycle)

private theorem valid145 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause145 P := by
  intro p161
  have w161 := sound 161 p161
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 56 := (w161.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 21 := (basis 371)
  exact (lt_irrefl _ cycle)

private theorem valid146 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause146 P := by
  intro p168
  have w168 := sound 168 p168
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 57 := (w168.1).le
      _ < nodeScore w 62 := (basis 327)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid147 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause147 P := by
  intro p169
  have w169 := sound 169 p169
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 57 := (w169.1).le
      _ < nodeScore w 62 := (basis 327)
      _ < nodeScore w 26 := (basis 466)
  exact (lt_irrefl _ cycle)

private theorem valid148 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause148 P := by
  intro p152
  have w152 := sound 152 p152
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 20 := (w152.1).le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid149 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause149 P := by
  intro p153
  have w153 := sound 153 p153
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 20 := (w153.1).le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid150 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause150 P := by
  intro p72
  have w72 := sound 72 p72
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 20 := (w72.1).le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid151 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause151 P := by
  intro p73
  have w73 := sound 73 p73
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 20 := (w73.1).le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid152 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause152 P := by
  intro p225
  have w225 := sound 225 p225
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 55 := (w225.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 42 := (basis 375)
  exact (lt_irrefl _ cycle)

private theorem valid153 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause153 P := by
  intro p226
  have w226 := sound 226 p226
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 55 := (w226.1).le
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 42 := (basis 375)
  exact (lt_irrefl _ cycle)

private theorem valid154 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause154 P := by
  intro p229
  have w229 := sound 229 p229
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 < nodeScore w 56 := (w229.2.2.2.2.2.1)
      _ < nodeScore w 62 := (basis 313)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid155 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause155 P := by
  intro p265
  have w265 := sound 265 p265
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 59 := (w265.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid156 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause156 P := by
  intro p266
  have w266 := sound 266 p266
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 59 := (w266.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid157 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause157 P := by
  intro p269
  have w269 := sound 269 p269
  have cycle : nodeScore w 48 < nodeScore w 48 := by
    calc
      nodeScore w 48 < nodeScore w 60 := (w269.2.2.2.2.2.2)
      _ < nodeScore w 45 := (basis 429)
      _ < nodeScore w 48 := (basis 257)
  exact (lt_irrefl _ cycle)

private theorem valid158 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause158 P := by
  intro p270
  have w270 := sound 270 p270
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 < nodeScore w 55 := (w270.2.2.2.2.1)
      _ < nodeScore w 57 := (basis 282)
      _ < nodeScore w 42 := (basis 375)
  exact (lt_irrefl _ cycle)

private theorem valid159 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause159 P := by
  intro p245
  have w245 := sound 245 p245
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 56 := (w245.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 42 := (basis 375)
  exact (lt_irrefl _ cycle)

private theorem valid160 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause160 P := by
  intro p246
  have w246 := sound 246 p246
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 56 := (w246.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 42 := (basis 375)
  exact (lt_irrefl _ cycle)

private theorem valid161 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause161 P := by
  intro p249
  have w249 := sound 249 p249
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 56 := (w249.1).le
      _ < nodeScore w 62 := (basis 313)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid162 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause162 P := by
  intro p250
  have w250 := sound 250 p250
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 56 := (w250.1).le
      _ < nodeScore w 62 := (basis 313)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid163 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause163 P := by
  intro p51
  have w51 := sound 51 p51
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 < nodeScore w 57 := (w51.2.2.1)
      _ < nodeScore w 38 := (basis 323)
      _ < nodeScore w 36 := (basis 180)
  exact (lt_irrefl _ cycle)

private theorem valid164 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause164 P := by
  intro p220
  have w220 := sound 220 p220
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 57 := (w220.1).le
      _ < nodeScore w 38 := (basis 323)
      _ < nodeScore w 36 := (basis 180)
  exact (lt_irrefl _ cycle)

private theorem valid165 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause165 P := by
  intro p60
  have w60 := sound 60 p60
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 40 := (w60.1).le
      _ < nodeScore w 42 := (basis 198)
      _ < nodeScore w 21 := (basis 370)
  exact (lt_irrefl _ cycle)

private theorem valid166 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause166 P := by
  intro p61
  have w61 := sound 61 p61
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 40 := (w61.1).le
      _ < nodeScore w 42 := (basis 198)
      _ < nodeScore w 21 := (basis 370)
  exact (lt_irrefl _ cycle)

private theorem valid167 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause167 P := by
  intro p205
  have w205 := sound 205 p205
  have cycle : nodeScore w 41 < nodeScore w 41 := by
    calc
      nodeScore w 41 ≤ nodeScore w 55 := (w205.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 41 := (basis 357)
  exact (lt_irrefl _ cycle)

private theorem valid168 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause168 P := by
  intro p206
  have w206 := sound 206 p206
  have cycle : nodeScore w 41 < nodeScore w 41 := by
    calc
      nodeScore w 41 ≤ nodeScore w 55 := (w206.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 41 := (basis 357)
  exact (lt_irrefl _ cycle)

private theorem valid169 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause169 P := by
  intro p239
  have w239 := sound 239 p239
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 62 := (w239.1).le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid170 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause170 P := by
  intro p70
  have w70 := sound 70 p70
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 26 := (w70.1).le
      _ < nodeScore w 11 := (basis 111)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid171 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause171 P := by
  intro p213
  have w213 := sound 213 p213
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 56 := (w213.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 44 := (basis 408)
  exact (lt_irrefl _ cycle)

private theorem valid172 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause172 P := by
  intro p214
  have w214 := sound 214 p214
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 56 := (w214.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 44 := (basis 408)
  exact (lt_irrefl _ cycle)

private theorem valid173 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause173 P := by
  intro p230
  have w230 := sound 230 p230
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 55 := (w230.1).le
      _ < nodeScore w 60 := (basis 296)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid174 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause174 P := by
  intro p233
  have w233 := sound 233 p233
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 57 := (w233.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid175 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause175 P := by
  intro p234
  have w234 := sound 234 p234
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 57 := (w234.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid176 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause176 P := by
  intro p273
  have w273 := sound 273 p273
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 60 := (w273.1).le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid177 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause177 P := by
  intro p274
  have w274 := sound 274 p274
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 60 := (w274.1).le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid178 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause178 P := by
  intro p155
  have w155 := sound 155 p155
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 57 := (w155.1).le
      _ < nodeScore w 17 := (basis 319)
      _ < nodeScore w 16 := (basis 62)
  exact (lt_irrefl _ cycle)

private theorem valid179 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause179 P := by
  intro p84
  have w84 := sound 84 p84
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 41 := (w84.1).le
      _ < nodeScore w 47 := (basis 237)
      _ < nodeScore w 26 := (basis 465)
  exact (lt_irrefl _ cycle)

private theorem valid180 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause180 P := by
  intro p0 p5
  have w0 := sound 0 p0
  have w5 := sound 5 p5
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 11 := (w5.1).symm.le
      _ < nodeScore w 10 := (basis 39)
      _ ≤ nodeScore w 14 := (w0.1).le
  exact (lt_irrefl _ cycle)

private theorem valid181 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause181 P := by
  intro p0 p10
  have w0 := sound 0 p0
  have w10 := sound 10 p10
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 12 := (w10.1).symm.le
      _ < nodeScore w 10 := (basis 40)
      _ ≤ nodeScore w 14 := (w0.1).le
  exact (lt_irrefl _ cycle)

private theorem valid182 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause182 P := by
  intro p6 p11
  have w6 := sound 6 p6
  have w11 := sound 11 p11
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 12 := (w11.1).symm.le
      _ < nodeScore w 11 := (basis 41)
      _ ≤ nodeScore w 35 := (w6.1).le
  exact (lt_irrefl _ cycle)

private theorem valid183 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause183 P := by
  intro p6 p12
  have w6 := sound 6 p6
  have w12 := sound 12 p12
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 17 := (w12.1).symm.le
      _ < nodeScore w 16 := (basis 62)
      _ < nodeScore w 11 := (basis 107)
      _ ≤ nodeScore w 35 := (w6.1).le
  exact (lt_irrefl _ cycle)

private theorem valid184 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause184 P := by
  intro p6 p13
  have w6 := sound 6 p6
  have w13 := sound 13 p13
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 21 := (w13.1).symm.le
      _ < nodeScore w 12 := (basis 128)
      _ < nodeScore w 11 := (basis 41)
      _ ≤ nodeScore w 35 := (w6.1).le
  exact (lt_irrefl _ cycle)

private theorem valid185 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause185 P := by
  intro p14 p39
  have w14 := sound 14 p14
  have w39 := sound 39 p39
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 < nodeScore w 47 := (w39.2.2.2.2.2.2)
      _ < nodeScore w 38 := (basis 252)
      _ ≤ nodeScore w 21 := (w14.1).symm.le
      _ < nodeScore w 24 := (basis 134)
  exact (lt_irrefl _ cycle)

private theorem valid186 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause186 P := by
  intro p118 p191
  have w118 := sound 118 p118
  have w191 := sound 191 p191
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 14 := (basis 77)
      _ ≤ nodeScore w 69 := (w118.1).le
  exact (lt_irrefl _ cycle)

private theorem valid187 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause187 P := by
  intro p42 p192
  have w42 := sound 42 p42
  have w192 := sound 192 p192
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 10 := (basis 91)
      _ ≤ nodeScore w 69 := (w42.1).le
  exact (lt_irrefl _ cycle)

private theorem valid188 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause188 P := by
  intro p14 p43
  have w14 := sound 14 p14
  have w43 := sound 43 p43
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 < nodeScore w 47 := (w43.2.2.2.2.2.2)
      _ < nodeScore w 38 := (basis 252)
      _ ≤ nodeScore w 21 := (w14.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid189 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause189 P := by
  intro p46 p191
  have w46 := sound 46 p46
  have w191 := sound 191 p191
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 12 := (basis 128)
      _ < nodeScore w 11 := (basis 41)
      _ ≤ nodeScore w 69 := (w46.1).le
  exact (lt_irrefl _ cycle)

private theorem valid190 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause190 P := by
  intro p122 p192
  have w122 := sound 122 p122
  have w192 := sound 192 p192
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 15 := (basis 95)
      _ ≤ nodeScore w 69 := (w122.1).le
  exact (lt_irrefl _ cycle)

private theorem valid191 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause191 P := by
  intro p46 p193
  have w46 := sound 46 p46
  have w193 := sound 193 p193
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 26 := (w193.1).symm.le
      _ < nodeScore w 11 := (basis 111)
      _ ≤ nodeScore w 69 := (w46.1).le
  exact (lt_irrefl _ cycle)

private theorem valid192 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause192 P := by
  intro p46 p194
  have w46 := sound 46 p46
  have w194 := sound 194 p194
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 12 := (basis 130)
      _ < nodeScore w 70 := (w46.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid193 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause193 P := by
  intro p14 p47
  have w14 := sound 14 p14
  have w47 := sound 47 p47
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 < nodeScore w 45 := (w47.2.2.2.2.2.2)
      _ < nodeScore w 38 := (basis 251)
      _ ≤ nodeScore w 21 := (w14.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid194 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause194 P := by
  intro p15 p20
  have w15 := sound 15 p15
  have w20 := sound 20 p20
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 12 := (w20.1).symm.le
      _ < nodeScore w 11 := (basis 41)
      _ ≤ nodeScore w 15 := (w15.1).le
  exact (lt_irrefl _ cycle)

private theorem valid195 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause195 P := by
  intro p11 p21
  have w11 := sound 11 p11
  have w21 := sound 21 p21
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 36 := (w21.1).le
      _ < nodeScore w 35 := (basis 176)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid196 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause196 P := by
  intro p190 p275
  have w190 := sound 190 p190
  have w275 := sound 275 p275
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 42 := (w275.1).symm.le
      _ < nodeScore w 44 := (w190.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid197 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause197 P := by
  intro p190 p276
  have w190 := sound 190 p190
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 44 := (w190.2.1)
      _ < nodeScore w 69 := (basis 409)
  exact (lt_irrefl _ cycle)

private theorem valid198 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause198 P := by
  intro p190 p280
  have w190 := sound 190 p190
  have w280 := sound 280 p280
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 57 := (w280.1).symm.le
      _ < nodeScore w 59 := (w190.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid199 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause199 P := by
  intro p277 p282
  have w277 := sound 277 p277
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 45 := (basis 429)
      _ ≤ nodeScore w 69 := (w277.1).le
  exact (lt_irrefl _ cycle)

private theorem valid200 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause200 P := by
  intro p122 p277
  have w122 := sound 122 p122
  have w277 := sound 277 p277
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 69 := (w122.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 36 := (basis 214)
      _ < nodeScore w 15 := (basis 284)
  exact (lt_irrefl _ cycle)

private theorem valid201 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause201 P := by
  intro p203 p277
  have w203 := sound 203 p203
  have w277 := sound 277 p277
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 69 := (w203.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 36 := (basis 214)
      _ < nodeScore w 35 := (basis 176)
  exact (lt_irrefl _ cycle)

private theorem valid202 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause202 P := by
  intro p207 p277
  have w207 := sound 207 p207
  have w277 := sound 277 p277
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 69 := (w207.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 36 := (basis 214)
  exact (lt_irrefl _ cycle)

private theorem valid203 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause203 P := by
  intro p123 p208
  have w123 := sound 123 p123
  have w208 := sound 208 p208
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 40 := (w208.1).symm.le
      _ < nodeScore w 19 := (basis 338)
      _ ≤ nodeScore w 59 := (w123.1).le
  exact (lt_irrefl _ cycle)

private theorem valid204 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause204 P := by
  intro p0 p209
  have w0 := sound 0 p0
  have w209 := sound 209 p209
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 55 := (w209.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 44 := (w0.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid205 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause205 P := by
  intro p0 p210
  have w0 := sound 0 p0
  have w210 := sound 210 p210
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 55 := (w210.1).le
      _ < nodeScore w 56 := (basis 281)
      _ < nodeScore w 44 := (w0.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid206 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause206 P := by
  intro p211 p283
  have w211 := sound 211 p211
  have w283 := sound 283 p283
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 69 := (w211.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 37 := (basis 310)
  exact (lt_irrefl _ cycle)

private theorem valid207 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause207 P := by
  intro p38 p277
  have w38 := sound 38 p38
  have w277 := sound 277 p277
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 10 := (basis 205)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid208 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause208 P := by
  intro p58 p98
  have w58 := sound 58 p58
  have w98 := sound 98 p98
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 10 := (w98.1).symm.le
      _ < nodeScore w 76 := (w58.2.2.2.2.1)
      _ < nodeScore w 78 := (basis 441)
  exact (lt_irrefl _ cycle)

private theorem valid209 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause209 P := by
  intro p99 p277
  have w99 := sound 99 p99
  have w277 := sound 277 p277
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 23 := (w99.1).symm.le
      _ < nodeScore w 69 := (basis 404)
      _ ≤ nodeScore w 45 := (w277.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid210 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause210 P := by
  intro p58 p102
  have w58 := sound 58 p58
  have w102 := sound 102 p102
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 11 := (w102.1).symm.le
      _ < nodeScore w 78 := (w58.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid211 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause211 P := by
  intro p39 p103
  have w39 := sound 39 p39
  have w103 := sound 103 p103
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 23 := (w103.1).symm.le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 47 := (w39.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid212 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause212 P := by
  intro p58 p106
  have w58 := sound 58 p58
  have w106 := sound 106 p106
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 12 := (w106.1).symm.le
      _ < nodeScore w 11 := (basis 41)
      _ < nodeScore w 78 := (w58.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid213 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause213 P := by
  intro p39 p107
  have w39 := sound 39 p39
  have w107 := sound 107 p107
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 24 := (w107.1).symm.le
      _ < nodeScore w 47 := (w39.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid214 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause214 P := by
  intro p39 p59
  have w39 := sound 39 p39
  have w59 := sound 59 p59
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 19 := (w59.1).symm.le
      _ ≤ nodeScore w 41 := (w39.1).le
      _ < nodeScore w 42 := (basis 199)
  exact (lt_irrefl _ cycle)

private theorem valid215 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause215 P := by
  intro p62 p98
  have w62 := sound 62 p62
  have w98 := sound 98 p98
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 10 := (w98.1).symm.le
      _ ≤ nodeScore w 70 := (w62.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid216 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause216 P := by
  intro p62 p102
  have w62 := sound 62 p62
  have w102 := sound 102 p102
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 11 := (w102.1).symm.le
      _ < nodeScore w 72 := (w62.2.2.2.2.2.1)
      _ < nodeScore w 78 := (basis 480)
  exact (lt_irrefl _ cycle)

private theorem valid217 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause217 P := by
  intro p248 p283
  have w248 := sound 248 p248
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 41 := (w248.1).symm.le
      _ < nodeScore w 69 := (basis 358)
      _ ≤ nodeScore w 62 := (w283.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid218 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause218 P := by
  intro p66 p251
  have w66 := sound 66 p66
  have w251 := sound 251 p251
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 38 := (w251.1).symm.le
      _ < nodeScore w 12 := (basis 242)
      _ ≤ nodeScore w 70 := (w66.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid219 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause219 P := by
  intro p123 p252
  have w123 := sound 123 p123
  have w252 := sound 252 p252
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 42 := (w252.1).symm.le
      _ < nodeScore w 21 := (basis 370)
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid220 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause220 P := by
  intro p15 p253
  have w15 := sound 15 p15
  have w253 := sound 253 p253
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 57 := (w253.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 47 := (w15.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid221 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause221 P := by
  intro p15 p254
  have w15 := sound 15 p15
  have w254 := sound 254 p254
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 57 := (w254.1).le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 47 := (w15.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid222 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause222 P := by
  intro p42 p277
  have w42 := sound 42 p42
  have w277 := sound 277 p277
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 69 := (w42.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 10 := (basis 205)
  exact (lt_irrefl _ cycle)

private theorem valid223 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause223 P := by
  intro p43 p123
  have w43 := sound 43 p43
  have w123 := sound 123 p123
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 19 := (w43.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
      _ < nodeScore w 44 := (basis 408)
  exact (lt_irrefl _ cycle)

private theorem valid224 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause224 P := by
  intro p46 p277
  have w46 := sound 46 p46
  have w277 := sound 277 p277
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 69 := (w46.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 12 := (basis 244)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid225 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause225 P := by
  intro p47 p83
  have w47 := sound 47 p47
  have w83 := sound 83 p83
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 < nodeScore w 19 := (w83.2.2.2.2.2.1)
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid226 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause226 P := by
  intro p87 p123
  have w87 := sound 87 p87
  have w123 := sound 123 p123
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 21 := (w87.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid227 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause227 P := by
  intro p7 p88
  have w7 := sound 7 p7
  have w88 := sound 88 p88
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 42 := (w88.1).le
      _ < nodeScore w 26 := (w7.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid228 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause228 P := by
  intro p7 p89
  have w7 := sound 7 p7
  have w89 := sound 89 p89
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 42 := (w89.1).le
      _ < nodeScore w 26 := (w7.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid229 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause229 P := by
  intro p103 p277
  have w103 := sound 103 p103
  have w277 := sound 277 p277
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 23 := (w103.1).symm.le
      _ < nodeScore w 69 := (basis 404)
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 47 := (basis 256)
  exact (lt_irrefl _ cycle)

private theorem valid230 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause230 P := by
  intro p47 p63
  have w47 := sound 47 p47
  have w63 := sound 63 p63
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 19 := (w63.1).symm.le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid231 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause231 P := by
  intro p47 p67
  have w47 := sound 47 p47
  have w67 := sound 67 p67
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 21 := (w67.1).symm.le
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid232 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause232 P := by
  intro p126 p283
  have w126 := sound 126 p126
  have w283 := sound 283 p283
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 69 := (w126.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 16 := (basis 305)
  exact (lt_irrefl _ cycle)

private theorem valid233 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause233 P := by
  intro p127 p208
  have w127 := sound 127 p127
  have w208 := sound 208 p208
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 40 := (w208.1).symm.le
      _ < nodeScore w 41 := (basis 197)
      _ < nodeScore w 20 := (basis 352)
      _ ≤ nodeScore w 59 := (w127.1).le
  exact (lt_irrefl _ cycle)

private theorem valid234 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause234 P := by
  intro p127 p212
  have w127 := sound 127 p127
  have w212 := sound 212 p212
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 41 := (w212.1).symm.le
      _ < nodeScore w 20 := (basis 352)
      _ ≤ nodeScore w 59 := (w127.1).le
  exact (lt_irrefl _ cycle)

private theorem valid235 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause235 P := by
  intro p58 p284
  have w58 := sound 58 p58
  have w284 := sound 284 p284
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 70 := (w58.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 14 := (basis 58)
      _ < nodeScore w 9 := (basis 69)
  exact (lt_irrefl _ cycle)

private theorem valid236 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause236 P := by
  intro p138 p284
  have w138 := sound 138 p138
  have w284 := sound 284 p284
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid237 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause237 P := by
  intro p142 p284
  have w142 := sound 142 p142
  have w284 := sound 284 p284
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid238 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause238 P := by
  intro p123 p143
  have w123 := sound 123 p123
  have w143 := sound 143 p143
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 19 := (w143.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
      _ < nodeScore w 60 := (basis 299)
  exact (lt_irrefl _ cycle)

private theorem valid239 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause239 P := by
  intro p11 p144
  have w11 := sound 11 p11
  have w144 := sound 144 p144
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 55 := (w144.1).le
      _ < nodeScore w 24 := (w11.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid240 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause240 P := by
  intro p11 p145
  have w11 := sound 11 p11
  have w145 := sound 145 p145
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 55 := (w145.1).le
      _ < nodeScore w 24 := (w11.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid241 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause241 P := by
  intro p146 p284
  have w146 := sound 146 p146
  have w284 := sound 284 p284
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 70 := (w146.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 17 := (basis 321)
  exact (lt_irrefl _ cycle)

private theorem valid242 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause242 P := by
  intro p204 p224
  have w204 := sound 204 p204
  have w224 := sound 224 p224
  have cycle : nodeScore w 57 < nodeScore w 57 := by
    calc
      nodeScore w 57 ≤ nodeScore w 40 := (w224.1).symm.le
      _ ≤ nodeScore w 56 := (w204.1).le
      _ < nodeScore w 57 := (basis 283)
  exact (lt_irrefl _ cycle)

private theorem valid243 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause243 P := by
  intro p227 p284
  have w227 := sound 227 p227
  have w284 := sound 284 p284
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 70 := (w227.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid244 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause244 P := by
  intro p231 p284
  have w231 := sound 231 p231
  have w284 := sound 284 p284
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 70 := (w231.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 38 := (basis 325)
  exact (lt_irrefl _ cycle)

private theorem valid245 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause245 P := by
  intro p126 p284
  have w126 := sound 126 p126
  have w284 := sound 284 p284
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 69 := (w126.1).le
      _ < nodeScore w 61 := (w284.2.2.2.2.2.2)
      _ < nodeScore w 16 := (basis 304)
  exact (lt_irrefl _ cycle)

private theorem valid246 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause246 P := by
  intro p47 p127
  have w47 := sound 47 p47
  have w127 := sound 127 p127
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 59 := (w127.1).le
      _ < nodeScore w 44 := (basis 408)
      _ ≤ nodeScore w 20 := (w47.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid247 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause247 P := by
  intro p190 p281
  have w190 := sound 190 p190
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 59 := (w190.2.2.1)
      _ < nodeScore w 69 := (basis 413)
  exact (lt_irrefl _ cycle)

private theorem valid248 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause248 P := by
  intro p278 p283
  have w278 := sound 278 p278
  have w283 := sound 283 p283
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 47 := (basis 471)
      _ ≤ nodeScore w 69 := (w278.1).le
  exact (lt_irrefl _ cycle)

private theorem valid249 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause249 P := by
  intro p58 p279
  have w58 := sound 58 p58
  have w279 := sound 279 p279
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 70 := (w58.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 11 := (basis 225)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid250 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause250 P := by
  intro p146 p279
  have w146 := sound 146 p146
  have w279 := sound 279 p279
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 70 := (w146.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 38 := (basis 252)
      _ < nodeScore w 17 := (basis 317)
  exact (lt_irrefl _ cycle)

private theorem valid251 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause251 P := by
  intro p62 p279
  have w62 := sound 62 p62
  have w279 := sound 279 p279
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 70 := (w62.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 11 := (basis 225)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid252 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause252 P := by
  intro p66 p279
  have w66 := sound 66 p66
  have w279 := sound 279 p279
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 70 := (w66.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 12 := (basis 245)
  exact (lt_irrefl _ cycle)

private theorem valid253 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause253 P := by
  intro p38 p279
  have w38 := sound 38 p38
  have w279 := sound 279 p279
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 11 := (basis 224)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid254 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause254 P := by
  intro p39 p63
  have w39 := sound 39 p39
  have w63 := sound 63 p63
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 19 := (w63.1).symm.le
      _ ≤ nodeScore w 41 := (w39.1).le
      _ < nodeScore w 42 := (basis 199)
      _ < nodeScore w 45 := (basis 253)
  exact (lt_irrefl _ cycle)

private theorem valid255 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause255 P := by
  intro p118 p283
  have w118 := sound 118 p118
  have w283 := sound 283 p283
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 69 := (w118.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid256 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause256 P := by
  intro p39 p119
  have w39 := sound 39 p39
  have w119 := sound 119 p119
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 41 := (basis 357)
      _ ≤ nodeScore w 19 := (w39.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid257 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause257 P := by
  intro p67 p147
  have w67 := sound 67 p67
  have w147 := sound 147 p147
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 60 := (w147.1).le
      _ < nodeScore w 45 := (basis 429)
      _ ≤ nodeScore w 21 := (w67.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid258 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause258 P := by
  intro p67 p127
  have w67 := sound 67 p67
  have w127 := sound 127 p127
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 59 := (w127.1).le
      _ < nodeScore w 44 := (basis 408)
      _ < nodeScore w 20 := (w67.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid259 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause259 P := by
  intro p42 p279
  have w42 := sound 42 p42
  have w279 := sound 279 p279
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 69 := (w42.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 11 := (basis 224)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid260 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause260 P := by
  intro p43 p127
  have w43 := sound 43 p43
  have w127 := sound 127 p127
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 59 := (w127.1).le
      _ < nodeScore w 44 := (basis 408)
      _ ≤ nodeScore w 19 := (w43.1).symm.le
      _ < nodeScore w 20 := (basis 78)
  exact (lt_irrefl _ cycle)

private theorem valid261 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause261 P := by
  intro p46 p279
  have w46 := sound 46 p46
  have w279 := sound 279 p279
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 69 := (w46.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 11 := (basis 224)
  exact (lt_irrefl _ cycle)

private theorem valid262 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause262 P := by
  intro p203 p279
  have w203 := sound 203 p203
  have w279 := sound 279 p279
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 69 := (w203.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 37 := (basis 233)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid263 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause263 P := by
  intro p223 p279
  have w223 := sound 223 p223
  have w279 := sound 279 p279
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 70 := (w223.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid264 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause264 P := by
  intro p227 p279
  have w227 := sound 227 p227
  have w279 := sound 279 p279
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 70 := (w227.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid265 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause265 P := by
  intro p231 p279
  have w231 := sound 231 p231
  have w279 := sound 279 p279
  have cycle : nodeScore w 38 < nodeScore w 38 := by
    calc
      nodeScore w 38 ≤ nodeScore w 70 := (w231.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 38 := (basis 252)
  exact (lt_irrefl _ cycle)

private theorem valid266 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause266 P := by
  intro p207 p279
  have w207 := sound 207 p207
  have w279 := sound 279 p279
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 69 := (w207.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 37 := (basis 233)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid267 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause267 P := by
  intro p211 p279
  have w211 := sound 211 p211
  have w279 := sound 279 p279
  have cycle : nodeScore w 37 < nodeScore w 37 := by
    calc
      nodeScore w 37 ≤ nodeScore w 69 := (w211.1).le
      _ < nodeScore w 46 := (w279.2.2.2.2.2.2)
      _ < nodeScore w 37 := (basis 233)
  exact (lt_irrefl _ cycle)

private theorem valid268 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause268 P := by
  intro p279 p284
  have w279 := sound 279 p279
  have w284 := sound 284 p284
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 47 := (basis 471)
      _ ≤ nodeScore w 70 := (w279.1).le
  exact (lt_irrefl _ cycle)

private theorem valid269 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause269 P := by
  intro p38 p191
  have w38 := sound 38 p38
  have w191 := sound 191 p191
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 9 := (basis 73)
  exact (lt_irrefl _ cycle)

private theorem valid270 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause270 P := by
  intro p122 p191
  have w122 := sound 122 p122
  have w191 := sound 191 p191
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 69 := (w122.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 17 := (basis 131)
      _ < nodeScore w 15 := (basis 61)
  exact (lt_irrefl _ cycle)

private theorem valid271 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause271 P := by
  intro p223 p243
  have w223 := sound 223 p223
  have w243 := sound 243 p243
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 35 := (w243.1).symm.le
      _ ≤ nodeScore w 70 := (w223.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid272 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause272 P := by
  intro p244 p264
  have w244 := sound 244 p244
  have w264 := sound 264 p264
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 44 := (w264.1).symm.le
      _ < nodeScore w 60 := (w244.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid273 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause273 P := by
  intro p223 p251
  have w223 := sound 223 p223
  have w251 := sound 251 p251
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 38 := (w251.1).symm.le
      _ < nodeScore w 35 := (basis 178)
      _ ≤ nodeScore w 70 := (w223.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid274 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause274 P := by
  intro p191 p281
  have w191 := sound 191 p191
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 21 := (basis 371)
      _ ≤ nodeScore w 69 := (w191.1).le
  exact (lt_irrefl _ cycle)

private theorem valid275 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause275 P := by
  intro p264 p282
  have w264 := sound 264 p264
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ ≤ nodeScore w 44 := (w264.1).symm.le
      _ < nodeScore w 69 := (basis 409)
  exact (lt_irrefl _ cycle)

private theorem valid276 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause276 P := by
  intro p227 p271
  have w227 := sound 227 p227
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ < nodeScore w 36 := (basis 180)
      _ ≤ nodeScore w 70 := (w227.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid277 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause277 P := by
  intro p123 p228
  have w123 := sound 123 p123
  have w228 := sound 228 p228
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 40 := (w228.1).symm.le
      _ < nodeScore w 19 := (basis 338)
      _ ≤ nodeScore w 59 := (w123.1).le
      _ < nodeScore w 60 := (basis 299)
  exact (lt_irrefl _ cycle)

private theorem valid278 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause278 P := by
  intro p191 p276
  have w191 := sound 191 p191
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 21 := (basis 370)
      _ ≤ nodeScore w 69 := (w191.1).le
  exact (lt_irrefl _ cycle)

private theorem valid279 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause279 P := by
  intro p98 p263
  have w98 := sound 98 p98
  have w263 := sound 263 p263
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 78 := (w98.1).le
      _ ≤ nodeScore w 36 := (w263.1).symm.le
      _ < nodeScore w 10 := (basis 201)
  exact (lt_irrefl _ cycle)

private theorem valid280 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause280 P := by
  intro p98 p267
  have w98 := sound 98 p98
  have w267 := sound 267 p267
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 78 := (w98.1).le
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 36 := (basis 179)
      _ < nodeScore w 10 := (basis 201)
  exact (lt_irrefl _ cycle)

private theorem valid281 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause281 P := by
  intro p102 p267
  have w102 := sound 102 p102
  have w267 := sound 267 p267
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 78 := (w102.1).le
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 11 := (basis 221)
  exact (lt_irrefl _ cycle)

private theorem valid282 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause282 P := by
  intro p231 p271
  have w231 := sound 231 p231
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ ≤ nodeScore w 70 := (w231.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid283 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause283 P := by
  intro p142 p231
  have w142 := sound 142 p142
  have w231 := sound 231 p231
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ ≤ nodeScore w 38 := (w231.1).symm.le
      _ < nodeScore w 36 := (basis 180)
      _ < nodeScore w 15 := (basis 284)
  exact (lt_irrefl _ cycle)

private theorem valid284 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause284 P := by
  intro p146 p231
  have w146 := sound 146 p146
  have w231 := sound 231 p231
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 70 := (w146.1).le
      _ ≤ nodeScore w 38 := (w231.1).symm.le
      _ < nodeScore w 17 := (basis 317)
  exact (lt_irrefl _ cycle)

private theorem valid285 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause285 P := by
  intro p275 p280
  have w275 := sound 275 p275
  have w280 := sound 280 p280
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 57 := (w280.1).symm.le
      _ < nodeScore w 59 := (w275.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid286 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause286 P := by
  intro p98 p271
  have w98 := sound 98 p98
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ < nodeScore w 36 := (basis 180)
      _ < nodeScore w 10 := (basis 201)
      _ ≤ nodeScore w 78 := (w98.1).le
  exact (lt_irrefl _ cycle)

private theorem valid287 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause287 P := by
  intro p102 p271
  have w102 := sound 102 p102
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ < nodeScore w 37 := (basis 181)
      _ < nodeScore w 11 := (basis 221)
      _ ≤ nodeScore w 78 := (w102.1).le
  exact (lt_irrefl _ cycle)

private theorem valid288 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause288 P := by
  intro p106 p271
  have w106 := sound 106 p106
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ < nodeScore w 12 := (basis 242)
      _ ≤ nodeScore w 78 := (w106.1).le
  exact (lt_irrefl _ cycle)

private theorem valid289 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause289 P := by
  intro p139 p224
  have w139 := sound 139 p139
  have w224 := sound 224 p224
  have cycle : nodeScore w 57 < nodeScore w 57 := by
    calc
      nodeScore w 57 ≤ nodeScore w 40 := (w224.1).symm.le
      _ < nodeScore w 19 := (basis 338)
      _ ≤ nodeScore w 57 := (w139.1).le
  exact (lt_irrefl _ cycle)

private theorem valid290 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause290 P := by
  intro p107 p119
  have w107 := sound 107 p107
  have w119 := sound 119 p119
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 24 := (w107.1).symm.le
      _ < nodeScore w 62 := (w119.2.2.2.2.2.2)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid291 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause291 P := by
  intro p58 p158
  have w58 := sound 58 p58
  have w158 := sound 158 p158
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 14 := (w158.1).symm.le
      _ < nodeScore w 9 := (basis 69)
      _ ≤ nodeScore w 70 := (w58.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid292 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause292 P := by
  intro p58 p162
  have w58 := sound 58 p58
  have w162 := sound 162 p162
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 < nodeScore w 15 := (w162.2.2.2.2.2.1)
      _ < nodeScore w 14 := (basis 57)
      _ < nodeScore w 9 := (basis 69)
      _ ≤ nodeScore w 70 := (w58.1).le
  exact (lt_irrefl _ cycle)

private theorem valid293 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause293 P := by
  intro p123 p163
  have w123 := sound 123 p123
  have w163 := sound 163 p163
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 20 := (w163.1).symm.le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid294 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause294 P := by
  intro p11 p164
  have w11 := sound 11 p11
  have w164 := sound 164 p164
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 56 := (w164.1).le
      _ < nodeScore w 26 := (w11.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid295 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause295 P := by
  intro p11 p165
  have w11 := sound 11 p11
  have w165 := sound 165 p165
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 56 := (w165.1).le
      _ < nodeScore w 26 := (w11.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid296 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause296 P := by
  intro p58 p166
  have w58 := sound 58 p58
  have w166 := sound 166 p166
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 17 := (w166.1).symm.le
      _ < nodeScore w 14 := (basis 59)
      _ < nodeScore w 9 := (basis 69)
      _ ≤ nodeScore w 70 := (w58.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid297 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause297 P := by
  intro p123 p167
  have w123 := sound 123 p123
  have w167 := sound 167 p167
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 21 := (w167.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid298 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause298 P := by
  intro p62 p162
  have w62 := sound 62 p62
  have w162 := sound 162 p162
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 16 := (w162.1).symm.le
      _ < nodeScore w 11 := (basis 107)
      _ < nodeScore w 72 := (w62.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid299 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause299 P := by
  intro p66 p271
  have w66 := sound 66 p66
  have w271 := sound 271 p271
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 38 := (w271.1).symm.le
      _ < nodeScore w 12 := (basis 242)
      _ ≤ nodeScore w 70 := (w66.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid300 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause300 P := by
  intro p38 p192
  have w38 := sound 38 p38
  have w192 := sound 192 p192
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 10 := (basis 91)
      _ < nodeScore w 9 := (basis 36)
  exact (lt_irrefl _ cycle)

private theorem valid301 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause301 P := by
  intro p275 p281
  have w275 := sound 275 p275
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 59 := (w275.2.2.1)
      _ < nodeScore w 69 := (basis 413)
  exact (lt_irrefl _ cycle)

private theorem valid302 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause302 P := by
  intro p192 p282
  have w192 := sound 192 p192
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 24 := (basis 424)
      _ ≤ nodeScore w 69 := (w192.1).le
  exact (lt_irrefl _ cycle)

private theorem valid303 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause303 P := by
  intro p158 p243
  have w158 := sound 158 p158
  have w243 := sound 243 p243
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 35 := (w243.1).symm.le
      _ < nodeScore w 14 := (basis 270)
      _ ≤ nodeScore w 72 := (w158.1).le
  exact (lt_irrefl _ cycle)

private theorem valid304 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause304 P := by
  intro p158 p247
  have w158 := sound 158 p158
  have w247 := sound 247 p247
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 37 := (w247.1).symm.le
      _ < nodeScore w 35 := (basis 177)
      _ < nodeScore w 14 := (basis 270)
      _ ≤ nodeScore w 72 := (w158.1).le
  exact (lt_irrefl _ cycle)

private theorem valid305 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause305 P := by
  intro p158 p251
  have w158 := sound 158 p158
  have w251 := sound 251 p251
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 38 := (w251.1).symm.le
      _ < nodeScore w 35 := (basis 178)
      _ < nodeScore w 14 := (basis 270)
      _ ≤ nodeScore w 72 := (w158.1).le
  exact (lt_irrefl _ cycle)

private theorem valid306 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause306 P := by
  intro p78 p162
  have w78 := sound 78 p78
  have w162 := sound 162 p162
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 72 := (w78.1).le
      _ ≤ nodeScore w 16 := (w162.1).symm.le
      _ < nodeScore w 14 := (basis 58)
      _ < nodeScore w 9 := (basis 69)
  exact (lt_irrefl _ cycle)

private theorem valid307 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause307 P := by
  intro p82 p162
  have w82 := sound 82 p82
  have w162 := sound 162 p162
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 72 := (w82.1).le
      _ ≤ nodeScore w 16 := (w162.1).symm.le
      _ < nodeScore w 11 := (basis 107)
  exact (lt_irrefl _ cycle)

private theorem valid308 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause308 P := by
  intro p67 p83
  have w67 := sound 67 p67
  have w83 := sound 83 p83
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 < nodeScore w 19 := (w83.2.2.2.2.2.1)
      _ < nodeScore w 21 := (basis 79)
      _ ≤ nodeScore w 45 := (w67.1).le
  exact (lt_irrefl _ cycle)

private theorem valid309 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause309 P := by
  intro p138 p162
  have w138 := sound 138 p138
  have w162 := sound 162 p162
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ < nodeScore w 15 := (w162.2.2.2.2.2.1)
      _ < nodeScore w 14 := (basis 57)
  exact (lt_irrefl _ cycle)

private theorem valid310 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause310 P := by
  intro p98 p178
  have w98 := sound 98 p98
  have w178 := sound 178 p178
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 15 := (w178.1).symm.le
      _ < nodeScore w 10 := (basis 87)
      _ ≤ nodeScore w 78 := (w98.1).le
  exact (lt_irrefl _ cycle)

private theorem valid311 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause311 P := by
  intro p179 p264
  have w179 := sound 179 p179
  have w264 := sound 264 p264
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 ≤ nodeScore w 60 := (w179.1).le
      _ ≤ nodeScore w 44 := (w264.1).symm.le
      _ < nodeScore w 23 := (basis 402)
  exact (lt_irrefl _ cycle)

private theorem valid312 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause312 P := by
  intro p183 p283
  have w183 := sound 183 p183
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 23 := (w183.1).symm.le
      _ < nodeScore w 69 := (basis 404)
      _ ≤ nodeScore w 62 := (w283.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid313 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause313 P := by
  intro p86 p106
  have w86 := sound 86 p86
  have w106 := sound 106 p106
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 12 := (w106.1).symm.le
      _ ≤ nodeScore w 72 := (w86.1).le
      _ < nodeScore w 78 := (basis 480)
  exact (lt_irrefl _ cycle)

private theorem valid314 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause314 P := by
  intro p227 p251
  have w227 := sound 227 p227
  have w251 := sound 251 p251
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 38 := (w251.1).symm.le
      _ < nodeScore w 37 := (basis 181)
      _ < nodeScore w 72 := (w227.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid315 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause315 P := by
  intro p166 p251
  have w166 := sound 166 p166
  have w251 := sound 251 p251
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 38 := (w251.1).symm.le
      _ < nodeScore w 17 := (basis 317)
      _ ≤ nodeScore w 72 := (w166.1).le
  exact (lt_irrefl _ cycle)

private theorem valid316 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause316 P := by
  intro p192 p276
  have w192 := sound 192 p192
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 24 := (basis 423)
      _ ≤ nodeScore w 69 := (w192.1).le
  exact (lt_irrefl _ cycle)

private theorem valid317 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause317 P := by
  intro p192 p277
  have w192 := sound 192 p192
  have w277 := sound 277 p277
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 24 := (basis 423)
      _ ≤ nodeScore w 69 := (w192.1).le
  exact (lt_irrefl _ cycle)

private theorem valid318 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause318 P := by
  intro p268 p283
  have w268 := sound 268 p268
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 44 := (w268.1).symm.le
      _ < nodeScore w 69 := (basis 409)
      _ ≤ nodeScore w 62 := (w283.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid319 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause319 P := by
  intro p79 p99
  have w79 := sound 79 p79
  have w99 := sound 99 p99
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 23 := (w99.1).symm.le
      _ < nodeScore w 45 := (w79.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid320 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause320 P := by
  intro p62 p106
  have w62 := sound 62 p62
  have w106 := sound 106 p106
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 12 := (w106.1).symm.le
      _ < nodeScore w 10 := (basis 40)
      _ ≤ nodeScore w 70 := (w62.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid321 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause321 P := by
  intro p193 p282
  have w193 := sound 193 p193
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 26 := (basis 466)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid322 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause322 P := by
  intro p193 p283
  have w193 := sound 193 p193
  have w283 := sound 283 p283
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 26 := (basis 466)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid323 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause323 P := by
  intro p193 p284
  have w193 := sound 193 p193
  have w284 := sound 284 p284
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 26 := (basis 466)
      _ < nodeScore w 27 := (basis 139)
      _ < nodeScore w 70 := (w193.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid324 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause324 P := by
  intro p193 p277
  have w193 := sound 193 p193
  have w277 := sound 277 p277
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 47 := (basis 256)
      _ < nodeScore w 26 := (basis 465)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid325 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause325 P := by
  intro p193 p278
  have w193 := sound 193 p193
  have w278 := sound 278 p278
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 47 := (w278.1).symm.le
      _ < nodeScore w 26 := (basis 465)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid326 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause326 P := by
  intro p193 p279
  have w193 := sound 193 p193
  have w279 := sound 279 p279
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 26 := (basis 465)
      _ < nodeScore w 27 := (basis 139)
      _ < nodeScore w 70 := (w193.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid327 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause327 P := by
  intro p62 p194
  have w62 := sound 62 p62
  have w194 := sound 194 p194
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 70 := (w62.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 11 := (basis 111)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid328 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause328 P := by
  intro p66 p194
  have w66 := sound 66 p66
  have w194 := sound 194 p194
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 70 := (w66.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 12 := (basis 130)
  exact (lt_irrefl _ cycle)

private theorem valid329 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause329 P := by
  intro p118 p194
  have w118 := sound 118 p118
  have w194 := sound 194 p194
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 69 := (w118.1).le
      _ < nodeScore w 25 := (w194.2.2.2.2.2.2)
      _ < nodeScore w 16 := (basis 114)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid330 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause330 P := by
  intro p138 p194
  have w138 := sound 138 p138
  have w194 := sound 194 p194
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 16 := (basis 115)
      _ < nodeScore w 14 := (basis 58)
  exact (lt_irrefl _ cycle)

private theorem valid331 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause331 P := by
  intro p158 p263
  have w158 := sound 158 p158
  have w263 := sound 263 p263
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 72 := (w158.1).le
      _ < nodeScore w 35 := (w263.2.2.2.2.1)
      _ < nodeScore w 14 := (basis 270)
  exact (lt_irrefl _ cycle)

private theorem valid332 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause332 P := by
  intro p139 p159
  have w139 := sound 139 p139
  have w159 := sound 159 p159
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 57 := (w159.1).le
      _ ≤ nodeScore w 19 := (w139.1).symm.le
      _ < nodeScore w 20 := (basis 78)
  exact (lt_irrefl _ cycle)

private theorem valid333 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause333 P := by
  intro p146 p194
  have w146 := sound 146 p146
  have w194 := sound 194 p194
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 70 := (w146.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 17 := (basis 133)
  exact (lt_irrefl _ cycle)

private theorem valid334 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause334 P := by
  intro p126 p194
  have w126 := sound 126 p126
  have w194 := sound 194 p194
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 69 := (w126.1).le
      _ < nodeScore w 25 := (w194.2.2.2.2.2.2)
      _ < nodeScore w 16 := (basis 114)
  exact (lt_irrefl _ cycle)

private theorem valid335 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause335 P := by
  intro p42 p194
  have w42 := sound 42 p42
  have w194 := sound 194 p194
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 69 := (w42.1).le
      _ < nodeScore w 25 := (w194.2.2.2.2.2.2)
      _ < nodeScore w 11 := (basis 110)
      _ < nodeScore w 10 := (basis 39)
  exact (lt_irrefl _ cycle)

private theorem valid336 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause336 P := by
  intro p78 p263
  have w78 := sound 78 p78
  have w263 := sound 263 p263
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 72 := (w78.1).le
      _ < nodeScore w 35 := (w263.2.2.2.2.1)
      _ < nodeScore w 9 := (basis 183)
  exact (lt_irrefl _ cycle)

private theorem valid337 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause337 P := by
  intro p59 p79
  have w59 := sound 59 p59
  have w79 := sound 79 p79
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 42 := (w79.1).le
      _ ≤ nodeScore w 19 := (w59.1).symm.le
      _ < nodeScore w 20 := (basis 78)
  exact (lt_irrefl _ cycle)

private theorem valid338 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause338 P := by
  intro p78 p267
  have w78 := sound 78 p78
  have w267 := sound 267 p267
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 < nodeScore w 78 := (w78.2.2.2.2.1)
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 36 := (basis 179)
      _ < nodeScore w 10 := (basis 201)
  exact (lt_irrefl _ cycle)

private theorem valid339 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause339 P := by
  intro p82 p267
  have w82 := sound 82 p82
  have w267 := sound 267 p267
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 72 := (w82.1).le
      _ < nodeScore w 78 := (basis 480)
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 11 := (basis 221)
  exact (lt_irrefl _ cycle)

private theorem valid340 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause340 P := by
  intro p59 p276
  have w59 := sound 59 p59
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ ≤ nodeScore w 19 := (w59.1).symm.le
      _ < nodeScore w 69 := (basis 340)
  exact (lt_irrefl _ cycle)

private theorem valid341 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause341 P := by
  intro p211 p277
  have w211 := sound 211 p211
  have w277 := sound 277 p277
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 38 := (basis 251)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 69 := (w211.1).le
  exact (lt_irrefl _ cycle)

private theorem valid342 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause342 P := by
  intro p11 p26
  have w11 := sound 11 p11
  have w26 := sound 26 p26
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 37 := (w26.1).le
      _ < nodeScore w 35 := (basis 177)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid343 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause343 P := by
  intro p22 p27
  have w22 := sound 22 p22
  have w27 := sound 27 p27
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 37 := (w27.1).le
      _ < nodeScore w 36 := (basis 179)
      _ ≤ nodeScore w 17 := (w22.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid344 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause344 P := by
  intro p138 p243
  have w138 := sound 138 p138
  have w243 := sound 243 p243
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ < nodeScore w 72 := (basis 385)
      _ ≤ nodeScore w 35 := (w243.1).symm.le
      _ < nodeScore w 14 := (basis 270)
  exact (lt_irrefl _ cycle)

private theorem valid345 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause345 P := by
  intro p264 p281
  have w264 := sound 264 p264
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 41 := (w264.2.2.2.2.1)
      _ < nodeScore w 69 := (basis 358)
  exact (lt_irrefl _ cycle)

private theorem valid346 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause346 P := by
  intro p162 p182
  have w162 := sound 162 p162
  have w182 := sound 182 p182
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 16 := (w182.1).symm.le
      _ ≤ nodeScore w 72 := (w162.1).le
      _ < nodeScore w 78 := (basis 480)
  exact (lt_irrefl _ cycle)

private theorem valid347 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause347 P := by
  intro p146 p166
  have w146 := sound 146 p146
  have w166 := sound 166 p166
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 17 := (w166.1).symm.le
      _ ≤ nodeScore w 70 := (w146.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid348 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause348 P := by
  intro p59 p119
  have w59 := sound 59 p59
  have w119 := sound 119 p119
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 42 := (basis 375)
      _ ≤ nodeScore w 19 := (w59.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid349 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause349 P := by
  intro p119 p272
  have w119 := sound 119 p119
  have w272 := sound 272 p272
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 40 := (w272.2.2.2.2.1)
      _ < nodeScore w 19 := (basis 338)
  exact (lt_irrefl _ cycle)

private theorem valid350 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause350 P := by
  intro p118 p282
  have w118 := sound 118 p118
  have w282 := sound 282 p282
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 69 := (w118.1).le
      _ ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 15 := (basis 289)
      _ < nodeScore w 14 := (basis 57)
  exact (lt_irrefl _ cycle)

private theorem valid351 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause351 P := by
  intro p122 p282
  have w122 := sound 122 p122
  have w282 := sound 282 p282
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 69 := (w122.1).le
      _ ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 15 := (basis 289)
  exact (lt_irrefl _ cycle)

private theorem valid352 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause352 P := by
  intro p122 p283
  have w122 := sound 122 p122
  have w283 := sound 283 p283
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 69 := (w122.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid353 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause353 P := by
  intro p207 p283
  have w207 := sound 207 p207
  have w283 := sound 283 p283
  have cycle : nodeScore w 36 < nodeScore w 36 := by
    calc
      nodeScore w 36 ≤ nodeScore w 69 := (w207.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 36 := (basis 179)
  exact (lt_irrefl _ cycle)

private theorem valid354 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause354 P := by
  intro p123 p248
  have w123 := sound 123 p123
  have w248 := sound 248 p248
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 59 := (w123.1).le
      _ < nodeScore w 60 := (basis 299)
      _ < nodeScore w 40 := (w248.2.2.2.2.2.1)
      _ < nodeScore w 19 := (basis 338)
  exact (lt_irrefl _ cycle)

private theorem valid355 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause355 P := by
  intro p119 p252
  have w119 := sound 119 p119
  have w252 := sound 252 p252
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 40 := (w252.2.2.2.2.2.1)
      _ < nodeScore w 19 := (basis 338)
  exact (lt_irrefl _ cycle)

private theorem valid356 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause356 P := by
  intro p126 p191
  have w126 := sound 126 p126
  have w191 := sound 191 p191
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 17 := (basis 131)
      _ < nodeScore w 16 := (basis 62)
      _ ≤ nodeScore w 69 := (w126.1).le
  exact (lt_irrefl _ cycle)

private theorem valid357 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause357 P := by
  intro p126 p192
  have w126 := sound 126 p126
  have w192 := sound 192 p192
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 17 := (basis 132)
      _ < nodeScore w 16 := (basis 62)
      _ ≤ nodeScore w 69 := (w126.1).le
  exact (lt_irrefl _ cycle)

private theorem valid358 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause358 P := by
  intro p127 p252
  have w127 := sound 127 p127
  have w252 := sound 252 p252
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 59 := (w127.1).le
      _ < nodeScore w 61 := (basis 314)
      _ < nodeScore w 41 := (w252.2.2.2.2.2.2)
      _ < nodeScore w 20 := (basis 352)
  exact (lt_irrefl _ cycle)

private theorem valid359 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause359 P := by
  intro p66 p284
  have w66 := sound 66 p66
  have w284 := sound 284 p284
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 70 := (w66.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 17 := (basis 321)
      _ < nodeScore w 12 := (basis 127)
  exact (lt_irrefl _ cycle)

private theorem valid360 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause360 P := by
  intro p278 p284
  have w278 := sound 278 p278
  have w284 := sound 284 p284
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 47 := (basis 471)
      _ < nodeScore w 48 := (basis 258)
      _ < nodeScore w 70 := (w278.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid361 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause361 P := by
  intro p162 p247
  have w162 := sound 162 p162
  have w247 := sound 247 p247
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 72 := (w162.1).le
      _ ≤ nodeScore w 37 := (w247.1).symm.le
      _ < nodeScore w 16 := (basis 300)
  exact (lt_irrefl _ cycle)

private theorem valid362 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause362 P := by
  intro p23 p39
  have w23 := sound 23 p23
  have w39 := sound 39 p39
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 < nodeScore w 47 := (w39.2.2.2.2.2.2)
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 36 := (basis 179)
      _ ≤ nodeScore w 24 := (w23.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid363 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause363 P := by
  intro p119 p268
  have w119 := sound 119 p119
  have w268 := sound 268 p268
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 57 := (basis 283)
      _ < nodeScore w 40 := (w268.2.2.2.2.1)
      _ < nodeScore w 19 := (basis 338)
  exact (lt_irrefl _ cycle)

private theorem valid364 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause364 P := by
  intro p24 p39
  have w24 := sound 24 p24
  have w39 := sound 39 p39
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 < nodeScore w 47 := (w39.2.2.2.2.2.2)
      _ < nodeScore w 38 := (basis 252)
      _ ≤ nodeScore w 24 := (w24.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid365 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause365 P := by
  intro p38 p276
  have w38 := sound 38 p38
  have w276 := sound 276 p276
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 9 := (basis 187)
  exact (lt_irrefl _ cycle)

private theorem valid366 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause366 P := by
  intro p42 p276
  have w42 := sound 42 p42
  have w276 := sound 276 p276
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 69 := (w42.1).le
      _ ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 12 := (basis 243)
      _ < nodeScore w 10 := (basis 40)
  exact (lt_irrefl _ cycle)

private theorem valid367 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause367 P := by
  intro p146 p186
  have w146 := sound 146 p146
  have w186 := sound 186 p186
  have cycle : nodeScore w 78 < nodeScore w 78 := by
    calc
      nodeScore w 78 ≤ nodeScore w 17 := (w186.1).symm.le
      _ ≤ nodeScore w 70 := (w146.1).le
      _ < nodeScore w 78 := (basis 439)
  exact (lt_irrefl _ cycle)

private theorem valid368 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause368 P := by
  intro p7 p16
  have w7 := sound 7 p7
  have w16 := sound 16 p16
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 36 := (w16.1).le
      _ < nodeScore w 35 := (basis 176)
      _ ≤ nodeScore w 16 := (w7.1).symm.le
      _ < nodeScore w 11 := (basis 107)
  exact (lt_irrefl _ cycle)

private theorem valid369 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause369 P := by
  intro p7 p17
  have w7 := sound 7 p7
  have w17 := sound 17 p17
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 36 := (w17.1).le
      _ < nodeScore w 35 := (basis 176)
      _ ≤ nodeScore w 16 := (w7.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid370 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause370 P := by
  intro p18 p22
  have w18 := sound 18 p18
  have w22 := sound 22 p22
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 36 := (w22.1).le
      _ ≤ nodeScore w 23 := (w18.1).symm.le
      _ < nodeScore w 24 := (basis 100)
      _ < nodeScore w 17 := (basis 132)
  exact (lt_irrefl _ cycle)

private theorem valid371 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause371 P := by
  intro p18 p23
  have w18 := sound 18 p18
  have w23 := sound 23 p23
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 36 := (w23.1).le
      _ ≤ nodeScore w 23 := (w18.1).symm.le
      _ < nodeScore w 24 := (basis 100)
  exact (lt_irrefl _ cycle)

private theorem valid372 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause372 P := by
  intro p18 p24
  have w18 := sound 18 p18
  have w24 := sound 24 p24
  have cycle : nodeScore w 23 < nodeScore w 23 := by
    calc
      nodeScore w 23 < nodeScore w 37 := (w24.2.2.2.2.2.2)
      _ < nodeScore w 36 := (basis 179)
      _ ≤ nodeScore w 23 := (w18.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid373 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause373 P := by
  intro p19 p282
  have w19 := sound 19 p19
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 38 := (basis 324)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 23 := (w19.1).symm.le
      _ < nodeScore w 69 := (basis 404)
  exact (lt_irrefl _ cycle)

private theorem valid374 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause374 P := by
  intro p19 p283
  have w19 := sound 19 p19
  have w283 := sound 283 p283
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ ≤ nodeScore w 23 := (w19.1).symm.le
      _ < nodeScore w 69 := (basis 404)
  exact (lt_irrefl _ cycle)

private theorem valid375 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause375 P := by
  intro p19 p284
  have w19 := sound 19 p19
  have w284 := sound 284 p284
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 38 := (basis 325)
      _ < nodeScore w 24 := (w19.2.2.2.2.2.2)
      _ < nodeScore w 70 := (basis 425)
  exact (lt_irrefl _ cycle)

private theorem valid376 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause376 P := by
  intro p19 p276
  have w19 := sound 19 p19
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 38 := (basis 250)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 23 := (w19.1).symm.le
      _ < nodeScore w 69 := (basis 404)
  exact (lt_irrefl _ cycle)

private theorem valid377 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause377 P := by
  intro p19 p277
  have w19 := sound 19 p19
  have w277 := sound 277 p277
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 38 := (basis 251)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 23 := (w19.1).symm.le
      _ < nodeScore w 69 := (basis 404)
  exact (lt_irrefl _ cycle)

private theorem valid378 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause378 P := by
  intro p19 p278
  have w19 := sound 19 p19
  have w278 := sound 278 p278
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 47 := (w278.1).symm.le
      _ < nodeScore w 37 := (basis 234)
      _ ≤ nodeScore w 23 := (w19.1).symm.le
      _ < nodeScore w 69 := (basis 404)
  exact (lt_irrefl _ cycle)

private theorem valid379 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause379 P := by
  intro p19 p279
  have w19 := sound 19 p19
  have w279 := sound 279 p279
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 38 := (basis 252)
      _ < nodeScore w 24 := (w19.2.2.2.2.2.2)
      _ < nodeScore w 70 := (basis 425)
  exact (lt_irrefl _ cycle)

private theorem valid380 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause380 P := by
  intro p7 p12
  have w7 := sound 7 p7
  have w12 := sound 12 p12
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 17 := (w12.1).symm.le
      _ < nodeScore w 16 := (basis 62)
      _ ≤ nodeScore w 35 := (w7.1).le
  exact (lt_irrefl _ cycle)

private theorem valid381 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause381 P := by
  intro p7 p13
  have w7 := sound 7 p7
  have w13 := sound 13 p13
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 21 := (w13.1).symm.le
      _ < nodeScore w 17 := (basis 131)
      _ < nodeScore w 16 := (basis 62)
      _ ≤ nodeScore w 35 := (w7.1).le
  exact (lt_irrefl _ cycle)

private theorem valid382 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause382 P := by
  intro p8 p11
  have w8 := sound 8 p8
  have w11 := sound 11 p11
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 35 := (w11.1).le
      _ ≤ nodeScore w 20 := (w8.1).symm.le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid383 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause383 P := by
  intro p8 p12
  have w8 := sound 8 p8
  have w12 := sound 12 p12
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 35 := (w12.1).le
      _ ≤ nodeScore w 20 := (w8.1).symm.le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid384 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause384 P := by
  intro p8 p13
  have w8 := sound 8 p8
  have w13 := sound 13 p13
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 35 := (w13.1).le
      _ ≤ nodeScore w 20 := (w8.1).symm.le
      _ < nodeScore w 21 := (basis 80)
  exact (lt_irrefl _ cycle)

private theorem valid385 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause385 P := by
  intro p9 p282
  have w9 := sound 9 p9
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 38 := (basis 324)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 20 := (w9.1).symm.le
      _ < nodeScore w 69 := (basis 354)
  exact (lt_irrefl _ cycle)

private theorem valid386 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause386 P := by
  intro p9 p283
  have w9 := sound 9 p9
  have w283 := sound 283 p283
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ ≤ nodeScore w 20 := (w9.1).symm.le
      _ < nodeScore w 69 := (basis 354)
  exact (lt_irrefl _ cycle)

private theorem valid387 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause387 P := by
  intro p9 p284
  have w9 := sound 9 p9
  have w284 := sound 284 p284
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 38 := (basis 325)
      _ < nodeScore w 21 := (w9.2.2.2.2.2.2)
      _ < nodeScore w 70 := (basis 372)
  exact (lt_irrefl _ cycle)

private theorem valid388 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause388 P := by
  intro p9 p276
  have w9 := sound 9 p9
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 38 := (basis 250)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 20 := (w9.1).symm.le
      _ < nodeScore w 69 := (basis 354)
  exact (lt_irrefl _ cycle)

private theorem valid389 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause389 P := by
  intro p9 p277
  have w9 := sound 9 p9
  have w277 := sound 277 p277
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 38 := (basis 251)
      _ < nodeScore w 37 := (basis 181)
      _ ≤ nodeScore w 20 := (w9.1).symm.le
      _ < nodeScore w 69 := (basis 354)
  exact (lt_irrefl _ cycle)

private theorem valid390 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause390 P := by
  intro p9 p278
  have w9 := sound 9 p9
  have w278 := sound 278 p278
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 47 := (w278.1).symm.le
      _ < nodeScore w 37 := (basis 234)
      _ ≤ nodeScore w 20 := (w9.1).symm.le
      _ < nodeScore w 69 := (basis 354)
  exact (lt_irrefl _ cycle)

private theorem valid391 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause391 P := by
  intro p9 p279
  have w9 := sound 9 p9
  have w279 := sound 279 p279
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 38 := (basis 252)
      _ < nodeScore w 21 := (w9.2.2.2.2.2.2)
      _ < nodeScore w 70 := (basis 372)
  exact (lt_irrefl _ cycle)

private theorem valid392 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause392 P := by
  intro p1 p5
  have w1 := sound 1 p1
  have w5 := sound 5 p5
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 11 := (w5.1).symm.le
      _ < nodeScore w 10 := (basis 39)
      _ < nodeScore w 4 := (basis 81)
      _ < nodeScore w 14 := (w1.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid393 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause393 P := by
  intro p1 p7
  have w1 := sound 1 p1
  have w7 := sound 7 p7
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 16 := (w7.1).symm.le
      _ < nodeScore w 15 := (basis 60)
      _ < nodeScore w 10 := (basis 87)
      _ ≤ nodeScore w 35 := (w1.1).le
  exact (lt_irrefl _ cycle)

private theorem valid394 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause394 P := by
  intro p1 p8
  have w1 := sound 1 p1
  have w8 := sound 8 p8
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 20 := (w8.1).symm.le
      _ < nodeScore w 11 := (basis 108)
      _ < nodeScore w 10 := (basis 39)
      _ ≤ nodeScore w 35 := (w1.1).le
  exact (lt_irrefl _ cycle)

private theorem valid395 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause395 P := by
  intro p5 p10
  have w5 := sound 5 p5
  have w10 := sound 10 p10
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 12 := (w10.1).symm.le
      _ < nodeScore w 11 := (basis 41)
      _ ≤ nodeScore w 14 := (w5.1).le
  exact (lt_irrefl _ cycle)

private theorem valid396 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause396 P := by
  intro p5 p15
  have w5 := sound 5 p5
  have w15 := sound 15 p15
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 15 := (w15.1).le
      _ < nodeScore w 14 := (basis 57)
      _ ≤ nodeScore w 11 := (w5.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid397 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause397 P := by
  intro p5 p16
  have w5 := sound 5 p5
  have w16 := sound 16 p16
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 36 := (w16.1).le
      _ < nodeScore w 35 := (basis 176)
      _ < nodeScore w 14 := (basis 270)
      _ ≤ nodeScore w 11 := (w5.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid398 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause398 P := by
  intro p20 p25
  have w20 := sound 20 p20
  have w25 := sound 25 p25
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 16 := (w25.1).le
      _ < nodeScore w 15 := (basis 60)
      _ ≤ nodeScore w 12 := (w20.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid399 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause399 P := by
  intro p5 p209
  have w5 := sound 5 p5
  have w209 := sound 209 p209
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 55 := (w209.1).le
      _ < nodeScore w 44 := (w5.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid400 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause400 P := by
  intro p5 p210
  have w5 := sound 5 p5
  have w210 := sound 210 p210
  have cycle : nodeScore w 44 < nodeScore w 44 := by
    calc
      nodeScore w 44 ≤ nodeScore w 55 := (w210.1).le
      _ < nodeScore w 44 := (w5.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid401 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause401 P := by
  intro p5 p253
  have w5 := sound 5 p5
  have w253 := sound 253 p253
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 57 := (w253.1).le
      _ < nodeScore w 47 := (w5.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid402 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause402 P := by
  intro p5 p254
  have w5 := sound 5 p5
  have w254 := sound 254 p254
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 57 := (w254.1).le
      _ < nodeScore w 47 := (w5.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid403 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause403 P := by
  intro p17 p88
  have w17 := sound 17 p17
  have w88 := sound 88 p88
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 42 := (w88.1).le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 26 := (w17.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid404 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause404 P := by
  intro p17 p89
  have w17 := sound 17 p17
  have w89 := sound 89 p89
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 42 := (w89.1).le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 26 := (w17.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid405 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause405 P := by
  intro p223 p284
  have w223 := sound 223 p223
  have w284 := sound 284 p284
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 70 := (w223.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid406 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause406 P := by
  intro p62 p284
  have w62 := sound 62 p62
  have w284 := sound 284 p284
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 70 := (w62.1).le
      _ ≤ nodeScore w 62 := (w284.1).symm.le
      _ < nodeScore w 16 := (basis 305)
      _ < nodeScore w 15 := (basis 60)
      _ < nodeScore w 10 := (basis 87)
  exact (lt_irrefl _ cycle)

private theorem valid407 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause407 P := by
  intro p278 p282
  have w278 := sound 278 p278
  have w282 := sound 282 p282
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 60 := (w282.1).symm.le
      _ < nodeScore w 62 := (basis 329)
      _ < nodeScore w 47 := (basis 471)
      _ ≤ nodeScore w 69 := (w278.1).le
  exact (lt_irrefl _ cycle)

private theorem valid408 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause408 P := by
  intro p43 p119
  have w43 := sound 43 p43
  have w119 := sound 119 p119
  have cycle : nodeScore w 19 < nodeScore w 19 := by
    calc
      nodeScore w 19 ≤ nodeScore w 56 := (w119.1).le
      _ < nodeScore w 59 := (basis 311)
      _ < nodeScore w 44 := (basis 408)
      _ ≤ nodeScore w 19 := (w43.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid409 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause409 P := by
  intro p142 p227
  have w142 := sound 142 p142
  have w227 := sound 227 p227
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ ≤ nodeScore w 36 := (w227.1).symm.le
      _ < nodeScore w 15 := (basis 284)
  exact (lt_irrefl _ cycle)

private theorem valid410 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause410 P := by
  intro p42 p191
  have w42 := sound 42 p42
  have w191 := sound 191 p191
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 69 := (w42.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 12 := (basis 128)
      _ < nodeScore w 10 := (basis 40)
  exact (lt_irrefl _ cycle)

private theorem valid411 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause411 P := by
  intro p118 p192
  have w118 := sound 118 p118
  have w192 := sound 192 p192
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 69 := (w118.1).le
      _ ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 15 := (basis 95)
      _ < nodeScore w 14 := (basis 57)
  exact (lt_irrefl _ cycle)

private theorem valid412 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause412 P := by
  intro p62 p166
  have w62 := sound 62 p62
  have w166 := sound 166 p166
  have cycle : nodeScore w 10 < nodeScore w 10 := by
    calc
      nodeScore w 10 ≤ nodeScore w 70 := (w62.1).le
      _ < nodeScore w 72 := (basis 385)
      _ ≤ nodeScore w 17 := (w166.1).symm.le
      _ < nodeScore w 15 := (basis 61)
      _ < nodeScore w 10 := (basis 87)
  exact (lt_irrefl _ cycle)

private theorem valid413 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause413 P := by
  intro p38 p194
  have w38 := sound 38 p38
  have w194 := sound 194 p194
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 69 := (w38.1).le
      _ < nodeScore w 25 := (w194.2.2.2.2.2.2)
      _ < nodeScore w 11 := (basis 110)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid414 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause414 P := by
  intro p58 p194
  have w58 := sound 58 p58
  have w194 := sound 194 p194
  have cycle : nodeScore w 9 < nodeScore w 9 := by
    calc
      nodeScore w 9 ≤ nodeScore w 70 := (w58.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 11 := (basis 111)
      _ < nodeScore w 9 := (basis 37)
  exact (lt_irrefl _ cycle)

private theorem valid415 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause415 P := by
  intro p122 p194
  have w122 := sound 122 p122
  have w194 := sound 194 p194
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 69 := (w122.1).le
      _ < nodeScore w 25 := (w194.2.2.2.2.2.2)
      _ < nodeScore w 16 := (basis 114)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid416 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause416 P := by
  intro p142 p194
  have w142 := sound 142 p142
  have w194 := sound 194 p194
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 16 := (basis 115)
      _ < nodeScore w 15 := (basis 60)
  exact (lt_irrefl _ cycle)

private theorem valid417 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause417 P := by
  intro p126 p279
  have w126 := sound 126 p126
  have w279 := sound 279 p279
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 38 := (basis 252)
      _ < nodeScore w 17 := (basis 317)
      _ < nodeScore w 70 := (w126.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid418 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause418 P := by
  intro p203 p283
  have w203 := sound 203 p203
  have w283 := sound 283 p283
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 69 := (w203.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
      _ < nodeScore w 37 := (basis 310)
      _ < nodeScore w 35 := (basis 177)
  exact (lt_irrefl _ cycle)

private theorem valid419 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause419 P := by
  intro p142 p247
  have w142 := sound 142 p142
  have w247 := sound 247 p247
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ < nodeScore w 36 := (w247.2.2.2.2.2.1)
      _ < nodeScore w 15 := (basis 284)
  exact (lt_irrefl _ cycle)

private theorem valid420 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause420 P := by
  intro p46 p192
  have w46 := sound 46 p46
  have w192 := sound 192 p192
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 69 := (w46.1).le
      _ ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 12 := (basis 129)
      _ < nodeScore w 11 := (basis 41)
  exact (lt_irrefl _ cycle)

private theorem valid421 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause421 P := by
  intro p118 p277
  have w118 := sound 118 p118
  have w277 := sound 277 p277
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 69 := (w118.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
      _ < nodeScore w 36 := (basis 214)
      _ < nodeScore w 35 := (basis 176)
      _ < nodeScore w 14 := (basis 270)
  exact (lt_irrefl _ cycle)

private theorem valid422 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause422 P := by
  intro p18 p27
  have w18 := sound 18 p18
  have w27 := sound 27 p27
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 37 := (w27.1).le
      _ < nodeScore w 25 := (w18.2.2.2.2.2.1)
      _ < nodeScore w 26 := (basis 121)
      _ < nodeScore w 17 := (basis 133)
  exact (lt_irrefl _ cycle)

private theorem valid423 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause423 P := by
  intro p18 p28
  have w18 := sound 18 p18
  have w28 := sound 28 p28
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 37 := (w28.1).le
      _ < nodeScore w 25 := (w18.2.2.2.2.2.1)
      _ < nodeScore w 26 := (basis 121)
  exact (lt_irrefl _ cycle)

private theorem valid424 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause424 P := by
  intro p18 p29
  have w18 := sound 18 p18
  have w29 := sound 29 p29
  have cycle : nodeScore w 26 < nodeScore w 26 := by
    calc
      nodeScore w 26 ≤ nodeScore w 38 := (w29.1).le
      _ < nodeScore w 26 := (w18.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid425 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause425 P := by
  intro p2 p12
  have w2 := sound 2 p2
  have w12 := sound 12 p12
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 17 := (w12.1).symm.le
      _ < nodeScore w 15 := (basis 61)
      _ ≤ nodeScore w 35 := (w2.1).le
  exact (lt_irrefl _ cycle)

private theorem valid426 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause426 P := by
  intro p2 p13
  have w2 := sound 2 p2
  have w13 := sound 13 p13
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 21 := (w13.1).symm.le
      _ < nodeScore w 17 := (basis 131)
      _ < nodeScore w 15 := (basis 61)
      _ ≤ nodeScore w 35 := (w2.1).le
  exact (lt_irrefl _ cycle)

private theorem valid427 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause427 P := by
  intro p20 p26
  have w20 := sound 20 p20
  have w26 := sound 26 p26
  have cycle : nodeScore w 6 < nodeScore w 6 := by
    calc
      nodeScore w 6 < nodeScore w 16 := (w26.2.1)
      _ < nodeScore w 15 := (basis 60)
      _ ≤ nodeScore w 12 := (w20.1).symm.le
      _ < nodeScore w 6 := (basis 122)
  exact (lt_irrefl _ cycle)

private theorem valid428 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause428 P := by
  intro p6 p10
  have w6 := sound 6 p6
  have w10 := sound 10 p10
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 12 := (w10.1).symm.le
      _ < nodeScore w 11 := (basis 41)
      _ < nodeScore w 5 := (basis 101)
      _ < nodeScore w 14 := (w6.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid429 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause429 P := by
  intro p2 p7
  have w2 := sound 2 p2
  have w7 := sound 7 p7
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 16 := (w7.1).symm.le
      _ < nodeScore w 15 := (basis 60)
      _ ≤ nodeScore w 35 := (w2.1).le
  exact (lt_irrefl _ cycle)

private theorem valid430 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause430 P := by
  intro p2 p8
  have w2 := sound 2 p2
  have w8 := sound 8 p8
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 20 := (w8.1).symm.le
      _ < nodeScore w 16 := (basis 112)
      _ < nodeScore w 15 := (basis 60)
      _ ≤ nodeScore w 35 := (w2.1).le
  exact (lt_irrefl _ cycle)

private theorem valid431 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause431 P := by
  intro p3 p12
  have w3 := sound 3 p3
  have w12 := sound 12 p12
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 35 := (w12.1).le
      _ ≤ nodeScore w 19 := (w3.1).symm.le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid432 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause432 P := by
  intro p3 p13
  have w3 := sound 3 p3
  have w13 := sound 13 p13
  have cycle : nodeScore w 21 < nodeScore w 21 := by
    calc
      nodeScore w 21 ≤ nodeScore w 35 := (w13.1).le
      _ ≤ nodeScore w 19 := (w3.1).symm.le
      _ < nodeScore w 21 := (basis 79)
  exact (lt_irrefl _ cycle)

private theorem valid433 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause433 P := by
  intro p3 p7
  have w3 := sound 3 p3
  have w7 := sound 7 p7
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 35 := (w7.1).le
      _ ≤ nodeScore w 19 := (w3.1).symm.le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 16 := (basis 112)
  exact (lt_irrefl _ cycle)

private theorem valid434 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause434 P := by
  intro p3 p8
  have w3 := sound 3 p3
  have w8 := sound 8 p8
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 35 := (w8.1).le
      _ ≤ nodeScore w 19 := (w3.1).symm.le
      _ < nodeScore w 20 := (basis 78)
  exact (lt_irrefl _ cycle)

private theorem valid435 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause435 P := by
  intro p4 p21
  have w4 := sound 4 p4
  have w21 := sound 21 p21
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 36 := (w21.1).le
      _ ≤ nodeScore w 19 := (w4.1).symm.le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 12 := (basis 128)
  exact (lt_irrefl _ cycle)

private theorem valid436 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause436 P := by
  intro p4 p22
  have w4 := sound 4 p4
  have w22 := sound 22 p22
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 36 := (w22.1).le
      _ ≤ nodeScore w 19 := (w4.1).symm.le
      _ < nodeScore w 21 := (basis 79)
      _ < nodeScore w 17 := (basis 131)
  exact (lt_irrefl _ cycle)

private theorem valid437 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause437 P := by
  intro p4 p23
  have w4 := sound 4 p4
  have w23 := sound 23 p23
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 36 := (w23.1).le
      _ ≤ nodeScore w 19 := (w4.1).symm.le
      _ < nodeScore w 24 := (basis 97)
  exact (lt_irrefl _ cycle)

private theorem valid438 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause438 P := by
  intro p4 p24
  have w4 := sound 4 p4
  have w24 := sound 24 p24
  have cycle : nodeScore w 24 < nodeScore w 24 := by
    calc
      nodeScore w 24 ≤ nodeScore w 38 := (w24.1).le
      _ < nodeScore w 21 := (w4.2.2.2.2.2.2)
      _ < nodeScore w 24 := (basis 134)
  exact (lt_irrefl _ cycle)

private theorem valid439 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause439 P := by
  intro p4 p16
  have w4 := sound 4 p4
  have w16 := sound 16 p16
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 36 := (w16.1).le
      _ ≤ nodeScore w 19 := (w4.1).symm.le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 11 := (basis 108)
  exact (lt_irrefl _ cycle)

private theorem valid440 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause440 P := by
  intro p4 p17
  have w4 := sound 4 p4
  have w17 := sound 17 p17
  have cycle : nodeScore w 16 < nodeScore w 16 := by
    calc
      nodeScore w 16 ≤ nodeScore w 36 := (w17.1).le
      _ ≤ nodeScore w 19 := (w4.1).symm.le
      _ < nodeScore w 20 := (basis 78)
      _ < nodeScore w 16 := (basis 112)
  exact (lt_irrefl _ cycle)

private theorem valid441 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause441 P := by
  intro p0 p277 p281
  have w0 := sound 0 p0
  have w277 := sound 277 p277
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 45 := (w0.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w277.1).le
  exact (lt_irrefl _ cycle)

private theorem valid442 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause442 P := by
  intro p204 p277 p283
  have w204 := sound 204 p204
  have w277 := sound 277 p277
  have w283 := sound 283 p283
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 < nodeScore w 62 := (w204.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w283.1).le
      _ ≤ nodeScore w 45 := (w277.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid443 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause443 P := by
  intro p11 p66 p243
  have w11 := sound 11 p11
  have w66 := sound 66 p66
  have w243 := sound 243 p243
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 35 := (w243.1).symm.le
      _ ≤ nodeScore w 12 := (w11.1).symm.le
      _ ≤ nodeScore w 70 := (w66.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid444 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause444 P := by
  intro p11 p66 p247
  have w11 := sound 11 p11
  have w66 := sound 66 p66
  have w247 := sound 247 p247
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 < nodeScore w 36 := (w247.2.2.2.2.2.1)
      _ < nodeScore w 35 := (basis 176)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
      _ ≤ nodeScore w 70 := (w66.1).le
  exact (lt_irrefl _ cycle)

private theorem valid445 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause445 P := by
  intro p67 p190 p277
  have w67 := sound 67 p67
  have w190 := sound 190 p190
  have w277 := sound 277 p277
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 21 := (w67.1).symm.le
      _ ≤ nodeScore w 23 := (w190.1).le
      _ < nodeScore w 69 := (basis 404)
      _ ≤ nodeScore w 45 := (w277.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid446 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause446 P := by
  intro p59 p123 p212
  have w59 := sound 59 p59
  have w123 := sound 123 p123
  have w212 := sound 212 p212
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 19 := (w59.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
      _ ≤ nodeScore w 41 := (w212.1).symm.le
      _ < nodeScore w 42 := (basis 199)
  exact (lt_irrefl _ cycle)

private theorem valid447 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause447 P := by
  intro p107 p123 p212
  have w107 := sound 107 p107
  have w123 := sound 123 p123
  have w212 := sound 212 p212
  have cycle : nodeScore w 41 < nodeScore w 41 := by
    calc
      nodeScore w 41 < nodeScore w 19 := (w107.2.2.2.2.1)
      _ ≤ nodeScore w 59 := (w123.1).le
      _ ≤ nodeScore w 41 := (w212.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid448 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause448 P := by
  intro p0 p138 p279
  have w0 := sound 0 p0
  have w138 := sound 138 p138
  have w279 := sound 279 p279
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 11 := (basis 225)
      _ < nodeScore w 10 := (basis 39)
      _ ≤ nodeScore w 14 := (w0.1).le
  exact (lt_irrefl _ cycle)

private theorem valid449 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause449 P := by
  intro p123 p191 p283
  have w123 := sound 123 p123
  have w191 := sound 191 p191
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 69 := (w283.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid450 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause450 P := by
  intro p15 p102 p263
  have w15 := sound 15 p15
  have w102 := sound 102 p102
  have w263 := sound 263 p263
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 78 := (w102.1).le
      _ ≤ nodeScore w 36 := (w263.1).symm.le
      _ < nodeScore w 15 := (basis 284)
      _ ≤ nodeScore w 11 := (w15.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid451 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause451 P := by
  intro p11 p106 p263
  have w11 := sound 11 p11
  have w106 := sound 106 p106
  have w263 := sound 263 p263
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 78 := (w106.1).le
      _ ≤ nodeScore w 36 := (w263.1).symm.le
      _ < nodeScore w 35 := (basis 176)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid452 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause452 P := by
  intro p39 p139 p264
  have w39 := sound 39 p39
  have w139 := sound 139 p139
  have w264 := sound 264 p264
  have cycle : nodeScore w 57 < nodeScore w 57 := by
    calc
      nodeScore w 57 < nodeScore w 41 := (w264.2.2.2.2.1)
      _ ≤ nodeScore w 19 := (w39.1).symm.le
      _ ≤ nodeScore w 57 := (w139.1).le
  exact (lt_irrefl _ cycle)

private theorem valid453 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause453 P := by
  intro p11 p106 p267
  have w11 := sound 11 p11
  have w106 := sound 106 p106
  have w267 := sound 267 p267
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 78 := (w106.1).le
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 35 := (basis 177)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid454 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause454 P := by
  intro p39 p191 p278
  have w39 := sound 39 p39
  have w191 := sound 191 p191
  have w278 := sound 278 p278
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 69 := (w278.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 24 := (basis 134)
      _ < nodeScore w 47 := (w39.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid455 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause455 P := by
  intro p39 p123 p232
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w232 := sound 232 p232
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 < nodeScore w 41 := (w232.2.2.2.2.2.2)
      _ ≤ nodeScore w 19 := (w39.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
  exact (lt_irrefl _ cycle)

private theorem valid456 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause456 P := by
  intro p123 p268 p280
  have w123 := sound 123 p123
  have w268 := sound 268 p268
  have w280 := sound 280 p280
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 44 := (w268.1).symm.le
      _ < nodeScore w 23 := (basis 402)
      _ < nodeScore w 21 := (w280.2.1)
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid457 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause457 P := by
  intro p127 p191 p282
  have w127 := sound 127 p127
  have w191 := sound 191 p191
  have w282 := sound 282 p282
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 69 := (w282.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 60 := (w127.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid458 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause458 P := by
  intro p127 p191 p283
  have w127 := sound 127 p127
  have w191 := sound 191 p191
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 69 := (w283.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 60 := (w127.2.2.2.2.2.2)
      _ < nodeScore w 62 := (basis 329)
  exact (lt_irrefl _ cycle)

private theorem valid459 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause459 P := by
  intro p127 p191 p277
  have w127 := sound 127 p127
  have w191 := sound 191 p191
  have w277 := sound 277 p277
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 69 := (w277.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 60 := (w127.2.2.2.2.2.2)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid460 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause460 P := by
  intro p47 p99 p275
  have w47 := sound 47 p47
  have w99 := sound 99 p99
  have w275 := sound 275 p275
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 23 := (w99.1).symm.le
      _ < nodeScore w 21 := (w275.2.1)
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid461 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause461 P := by
  intro p47 p191 p277
  have w47 := sound 47 p47
  have w191 := sound 191 p191
  have w277 := sound 277 p277
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 69 := (w277.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid462 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause462 P := by
  intro p47 p191 p278
  have w47 := sound 47 p47
  have w191 := sound 191 p191
  have w278 := sound 278 p278
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 69 := (w278.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
      _ < nodeScore w 47 := (basis 256)
  exact (lt_irrefl _ cycle)

private theorem valid463 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause463 P := by
  intro p47 p59 p275
  have w47 := sound 47 p47
  have w59 := sound 59 p59
  have w275 := sound 275 p275
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 19 := (w59.1).symm.le
      _ < nodeScore w 20 := (basis 78)
      _ ≤ nodeScore w 44 := (w47.1).le
      _ ≤ nodeScore w 42 := (w275.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid464 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause464 P := by
  intro p0 p62 p158
  have w0 := sound 0 p0
  have w62 := sound 62 p62
  have w158 := sound 158 p158
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 14 := (w158.1).symm.le
      _ ≤ nodeScore w 10 := (w0.1).symm.le
      _ ≤ nodeScore w 70 := (w62.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid465 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause465 P := by
  intro p11 p66 p263
  have w11 := sound 11 p11
  have w66 := sound 66 p66
  have w263 := sound 263 p263
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 < nodeScore w 35 := (w263.2.2.2.2.1)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
      _ ≤ nodeScore w 70 := (w66.1).le
      _ < nodeScore w 72 := (basis 385)
  exact (lt_irrefl _ cycle)

private theorem valid466 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause466 P := by
  intro p11 p66 p267
  have w11 := sound 11 p11
  have w66 := sound 66 p66
  have w267 := sound 267 p267
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 < nodeScore w 35 := (w267.2.2.2.2.1)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
      _ ≤ nodeScore w 70 := (w66.1).le
  exact (lt_irrefl _ cycle)

private theorem valid467 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause467 P := by
  intro p59 p123 p232
  have w59 := sound 59 p59
  have w123 := sound 123 p123
  have w232 := sound 232 p232
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 42 := (w232.1).symm.le
      _ ≤ nodeScore w 19 := (w59.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
      _ < nodeScore w 60 := (basis 299)
  exact (lt_irrefl _ cycle)

private theorem valid468 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause468 P := by
  intro p123 p159 p275
  have w123 := sound 123 p123
  have w159 := sound 159 p159
  have w275 := sound 275 p275
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 57 := (w159.1).le
      _ < nodeScore w 59 := (w275.2.2.1)
      _ ≤ nodeScore w 19 := (w123.1).symm.le
      _ < nodeScore w 20 := (basis 78)
  exact (lt_irrefl _ cycle)

private theorem valid469 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause469 P := by
  intro p67 p79 p275
  have w67 := sound 67 p67
  have w79 := sound 79 p79
  have w275 := sound 275 p275
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 42 := (w79.1).le
      _ ≤ nodeScore w 44 := (w275.1).le
      _ < nodeScore w 20 := (w67.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid470 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause470 P := by
  intro p67 p99 p275
  have w67 := sound 67 p67
  have w99 := sound 99 p99
  have w275 := sound 275 p275
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 23 := (w99.1).symm.le
      _ < nodeScore w 21 := (w275.2.1)
      _ ≤ nodeScore w 45 := (w67.1).le
  exact (lt_irrefl _ cycle)

private theorem valid471 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause471 P := by
  intro p39 p192 p278
  have w39 := sound 39 p39
  have w192 := sound 192 p192
  have w278 := sound 278 p278
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 69 := (w278.1).le
      _ ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 47 := (w39.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid472 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause472 P := by
  intro p212 p264 p275
  have w212 := sound 212 p212
  have w264 := sound 264 p264
  have w275 := sound 275 p275
  have cycle : nodeScore w 60 < nodeScore w 60 := by
    calc
      nodeScore w 60 ≤ nodeScore w 44 := (w264.1).symm.le
      _ ≤ nodeScore w 42 := (w275.1).symm.le
      _ < nodeScore w 60 := (w212.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid473 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause473 P := by
  intro p192 p272 p283
  have w192 := sound 192 p192
  have w272 := sound 272 p272
  have w283 := sound 283 p283
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 45 := (w272.1).symm.le
      _ < nodeScore w 24 := (basis 423)
      _ ≤ nodeScore w 69 := (w192.1).le
      _ ≤ nodeScore w 62 := (w283.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid474 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause474 P := by
  intro p99 p127 p275
  have w99 := sound 99 p99
  have w127 := sound 127 p127
  have w275 := sound 275 p275
  have cycle : nodeScore w 45 < nodeScore w 45 := by
    calc
      nodeScore w 45 ≤ nodeScore w 23 := (w99.1).symm.le
      _ < nodeScore w 21 := (w275.2.1)
      _ < nodeScore w 60 := (w127.2.2.2.2.2.2)
      _ < nodeScore w 45 := (basis 429)
  exact (lt_irrefl _ cycle)

private theorem valid475 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause475 P := by
  intro p119 p192 p278
  have w119 := sound 119 p119
  have w192 := sound 192 p192
  have w278 := sound 278 p278
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 69 := (w278.1).le
      _ ≤ nodeScore w 24 := (w192.1).symm.le
      _ < nodeScore w 62 := (w119.2.2.2.2.2.2)
      _ < nodeScore w 47 := (basis 471)
  exact (lt_irrefl _ cycle)

private theorem valid476 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause476 P := by
  intro p47 p59 p280
  have w47 := sound 47 p47
  have w59 := sound 59 p59
  have w280 := sound 280 p280
  have cycle : nodeScore w 42 < nodeScore w 42 := by
    calc
      nodeScore w 42 ≤ nodeScore w 19 := (w59.1).symm.le
      _ < nodeScore w 20 := (basis 78)
      _ ≤ nodeScore w 44 := (w47.1).le
      _ < nodeScore w 42 := (w280.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid477 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause477 P := by
  intro p47 p159 p280
  have w47 := sound 47 p47
  have w159 := sound 159 p159
  have w280 := sound 280 p280
  have cycle : nodeScore w 20 < nodeScore w 20 := by
    calc
      nodeScore w 20 ≤ nodeScore w 57 := (w159.1).le
      _ ≤ nodeScore w 59 := (w280.1).le
      _ < nodeScore w 44 := (basis 408)
      _ ≤ nodeScore w 20 := (w47.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid478 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause478 P := by
  intro p47 p123 p272
  have w47 := sound 47 p47
  have w123 := sound 123 p123
  have w272 := sound 272 p272
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 < nodeScore w 43 := (w272.2.2.2.2.2.1)
      _ < nodeScore w 19 := (w47.2.2.2.2.2.1)
      _ ≤ nodeScore w 59 := (w123.1).le
  exact (lt_irrefl _ cycle)

private theorem valid479 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause479 P := by
  intro p7 p193 p276
  have w7 := sound 7 p7
  have w193 := sound 193 p193
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 26 := (w7.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid480 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause480 P := by
  intro p22 p166 p263
  have w22 := sound 22 p22
  have w166 := sound 166 p166
  have w263 := sound 263 p263
  have cycle : nodeScore w 17 < nodeScore w 17 := by
    calc
      nodeScore w 17 ≤ nodeScore w 72 := (w166.1).le
      _ < nodeScore w 78 := (basis 480)
      _ ≤ nodeScore w 36 := (w263.1).symm.le
      _ ≤ nodeScore w 17 := (w22.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid481 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause481 P := by
  intro p67 p123 p272
  have w67 := sound 67 p67
  have w123 := sound 123 p123
  have w272 := sound 272 p272
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 45 := (w272.1).symm.le
      _ ≤ nodeScore w 21 := (w67.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid482 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause482 P := by
  intro p11 p86 p263
  have w11 := sound 11 p11
  have w86 := sound 86 p86
  have w263 := sound 263 p263
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 72 := (w86.1).le
      _ < nodeScore w 35 := (w263.2.2.2.2.1)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid483 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause483 P := by
  intro p11 p86 p267
  have w11 := sound 11 p11
  have w86 := sound 86 p86
  have w267 := sound 267 p267
  have cycle : nodeScore w 12 < nodeScore w 12 := by
    calc
      nodeScore w 12 ≤ nodeScore w 72 := (w86.1).le
      _ < nodeScore w 78 := (basis 480)
      _ ≤ nodeScore w 37 := (w267.1).symm.le
      _ < nodeScore w 35 := (basis 177)
      _ ≤ nodeScore w 12 := (w11.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid484 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause484 P := by
  intro p67 p123 p268
  have w67 := sound 67 p67
  have w123 := sound 123 p123
  have w268 := sound 268 p268
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 44 := (w268.1).symm.le
      _ < nodeScore w 45 := (basis 219)
      _ ≤ nodeScore w 21 := (w67.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid485 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause485 P := by
  intro p47 p123 p268
  have w47 := sound 47 p47
  have w123 := sound 123 p123
  have w268 := sound 268 p268
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 44 := (w268.1).symm.le
      _ ≤ nodeScore w 20 := (w47.1).symm.le
      _ < nodeScore w 21 := (basis 80)
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid486 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause486 P := by
  intro p15 p278 p281
  have w15 := sound 15 p15
  have w278 := sound 278 p278
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 60 := (basis 326)
      _ < nodeScore w 47 := (w15.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w278.1).le
  exact (lt_irrefl _ cycle)

private theorem valid487 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause487 P := by
  intro p5 p278 p281
  have w5 := sound 5 p5
  have w278 := sound 278 p278
  have w281 := sound 281 p281
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 57 := (w281.1).symm.le
      _ < nodeScore w 47 := (w5.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w278.1).le
  exact (lt_irrefl _ cycle)

private theorem valid488 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause488 P := by
  intro p5 p138 p279
  have w5 := sound 5 p5
  have w138 := sound 138 p138
  have w279 := sound 279 p279
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 11 := (basis 225)
      _ ≤ nodeScore w 14 := (w5.1).le
  exact (lt_irrefl _ cycle)

private theorem valid489 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause489 P := by
  intro p39 p142 p279
  have w39 := sound 39 p39
  have w142 := sound 142 p142
  have w279 := sound 279 p279
  have cycle : nodeScore w 15 < nodeScore w 15 := by
    calc
      nodeScore w 15 ≤ nodeScore w 70 := (w142.1).le
      _ ≤ nodeScore w 47 := (w279.1).symm.le
      _ < nodeScore w 37 := (basis 234)
      _ < nodeScore w 15 := (w39.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid490 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause490 P := by
  intro p17 p146 p227
  have w17 := sound 17 p17
  have w146 := sound 146 p146
  have w227 := sound 227 p227
  have cycle : nodeScore w 70 < nodeScore w 70 := by
    calc
      nodeScore w 70 ≤ nodeScore w 17 := (w146.1).symm.le
      _ < nodeScore w 16 := (basis 62)
      _ ≤ nodeScore w 36 := (w17.1).le
      _ ≤ nodeScore w 70 := (w227.1).le
  exact (lt_irrefl _ cycle)

private theorem valid491 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause491 P := by
  intro p17 p102 p263
  have w17 := sound 17 p17
  have w102 := sound 102 p102
  have w263 := sound 263 p263
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 78 := (w102.1).le
      _ ≤ nodeScore w 36 := (w263.1).symm.le
      _ ≤ nodeScore w 16 := (w17.1).symm.le
      _ < nodeScore w 11 := (basis 107)
  exact (lt_irrefl _ cycle)

private theorem valid492 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause492 P := by
  intro p5 p62 p158
  have w5 := sound 5 p5
  have w62 := sound 62 p62
  have w158 := sound 158 p158
  have cycle : nodeScore w 72 < nodeScore w 72 := by
    calc
      nodeScore w 72 ≤ nodeScore w 14 := (w158.1).symm.le
      _ ≤ nodeScore w 11 := (w5.1).symm.le
      _ < nodeScore w 72 := (w62.2.2.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid493 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause493 P := by
  intro p47 p103 p275
  have w47 := sound 47 p47
  have w103 := sound 103 p103
  have w275 := sound 275 p275
  have cycle : nodeScore w 47 < nodeScore w 47 := by
    calc
      nodeScore w 47 ≤ nodeScore w 23 := (w103.1).symm.le
      _ < nodeScore w 21 := (w275.2.1)
      _ < nodeScore w 45 := (w47.2.2.2.2.2.2)
      _ < nodeScore w 47 := (basis 256)
  exact (lt_irrefl _ cycle)

private theorem valid494 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause494 P := by
  intro p17 p193 p276
  have w17 := sound 17 p17
  have w193 := sound 193 p193
  have w276 := sound 276 p276
  have cycle : nodeScore w 69 < nodeScore w 69 := by
    calc
      nodeScore w 69 ≤ nodeScore w 42 := (w276.1).symm.le
      _ < nodeScore w 45 := (basis 253)
      _ < nodeScore w 26 := (w17.2.2.2.2.2.2)
      _ ≤ nodeScore w 69 := (w193.1).le
  exact (lt_irrefl _ cycle)

private theorem valid495 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause495 P := by
  intro p11 p194 p223
  have w11 := sound 11 p11
  have w194 := sound 194 p194
  have w223 := sound 223 p223
  have cycle : nodeScore w 35 < nodeScore w 35 := by
    calc
      nodeScore w 35 ≤ nodeScore w 70 := (w223.1).le
      _ ≤ nodeScore w 26 := (w194.1).symm.le
      _ < nodeScore w 12 := (basis 130)
      _ ≤ nodeScore w 35 := (w11.1).le
  exact (lt_irrefl _ cycle)

private theorem valid496 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause496 P := by
  intro p5 p82 p263
  have w5 := sound 5 p5
  have w82 := sound 82 p82
  have w263 := sound 263 p263
  have cycle : nodeScore w 11 < nodeScore w 11 := by
    calc
      nodeScore w 11 ≤ nodeScore w 72 := (w82.1).le
      _ < nodeScore w 35 := (w263.2.2.2.2.1)
      _ < nodeScore w 14 := (basis 270)
      _ ≤ nodeScore w 11 := (w5.1).symm.le
  exact (lt_irrefl _ cycle)

private theorem valid497 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause497 P := by
  intro p67 p138 p247
  have w67 := sound 67 p67
  have w138 := sound 138 p138
  have w247 := sound 247 p247
  have cycle : nodeScore w 14 < nodeScore w 14 := by
    calc
      nodeScore w 14 ≤ nodeScore w 70 := (w138.1).le
      _ < nodeScore w 36 := (w247.2.2.2.2.2.1)
      _ < nodeScore w 14 := (w67.2.2.2.1)
  exact (lt_irrefl _ cycle)

private theorem valid498 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause498 P := by
  intro p39 p123 p264 p280
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w264 := sound 264 p264
  have w280 := sound 280 p280
  have cycle : nodeScore w 59 < nodeScore w 59 := by
    calc
      nodeScore w 59 ≤ nodeScore w 57 := (w280.1).symm.le
      _ < nodeScore w 41 := (w264.2.2.2.2.1)
      _ ≤ nodeScore w 19 := (w39.1).symm.le
      _ ≤ nodeScore w 59 := (w123.1).le
  exact (lt_irrefl _ cycle)

private theorem valid499 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause499 P := by
  intro p123 p191 p272 p277
  have w123 := sound 123 p123
  have w191 := sound 191 p191
  have w272 := sound 272 p272
  have w277 := sound 277 p277
  have cycle : nodeScore w 62 < nodeScore w 62 := by
    calc
      nodeScore w 62 ≤ nodeScore w 45 := (w272.1).symm.le
      _ ≤ nodeScore w 69 := (w277.1).le
      _ ≤ nodeScore w 21 := (w191.1).symm.le
      _ < nodeScore w 62 := (w123.2.2.2.2.2.2)
  exact (lt_irrefl _ cycle)

private theorem valid500 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause500 P := by
  intro p39 p123 p244 p275
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w244 := sound 244 p244
  have w275 := sound 275 p275
  have cycle : nodeScore w 41 < nodeScore w 41 := by
    calc
      nodeScore w 41 ≤ nodeScore w 57 := (w244.1).le
      _ < nodeScore w 59 := (w275.2.2.1)
      _ ≤ nodeScore w 19 := (w123.1).symm.le
      _ ≤ nodeScore w 41 := (w39.1).le
  exact (lt_irrefl _ cycle)

private theorem valid501 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause501 P := by
  intro p39 p123 p190 p244
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w190 := sound 190 p190
  have w244 := sound 244 p244
  have cycle : nodeScore w 57 < nodeScore w 57 := by
    calc
      nodeScore w 57 < nodeScore w 59 := (w190.2.2.1)
      _ ≤ nodeScore w 19 := (w123.1).symm.le
      _ ≤ nodeScore w 41 := (w39.1).le
      _ ≤ nodeScore w 57 := (w244.1).le
  exact (lt_irrefl _ cycle)

private theorem valid502 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause502 P := by
  intro p0 p7 p11 p15 p22 p25 p192 p39 p123 p204 p275 p283 p162 p67 p86 p146 p227 p243 p264 p98 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w25 := sound 25 p25
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w283 := sound 283 p283
  have w162 := sound 162 p162
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w227 := sound 227 p227
  have w243 := sound 243 p243
  have w264 := sound 264 p264
  have w98 := sound 98 p98
  have w187 := sound 187 p187
  exact residual_34293612544_0 w
    (w0.1)
    (w11.1)
    (w15.1)
    (w22.1)
    (w39.1)
    (w123.1)
    (w204.1)
    (w275.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (w98.1)
    (w187.1)
    (basis 41)
    (basis 78)
    (basis 79)
    (basis 96)
    (basis 118)

private theorem valid503 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause503 P := by
  intro p0 p7 p11 p15 p22 p25 p192 p39 p123 p204 p275 p283 p162 p67 p86 p146 p227 p243 p264 p102 p178
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w25 := sound 25 p25
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w283 := sound 283 p283
  have w162 := sound 162 p162
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w227 := sound 227 p227
  have w243 := sound 243 p243
  have w264 := sound 264 p264
  have w102 := sound 102 p102
  have w178 := sound 178 p178
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

private theorem valid504 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause504 P := by
  intro p0 p7 p11 p15 p22 p25 p192 p39 p123 p204 p275 p283 p162 p67 p86 p146 p227 p243 p264 p102 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w25 := sound 25 p25
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w283 := sound 283 p283
  have w162 := sound 162 p162
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w227 := sound 227 p227
  have w243 := sound 243 p243
  have w264 := sound 264 p264
  have w102 := sound 102 p102
  have w187 := sound 187 p187
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

private theorem valid505 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause505 P := by
  intro p0 p7 p11 p15 p22 p28 p243 p39 p67 p123 p264 p146 p162 p283 p275 p86 p192 p204 p227 p98 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w28 := sound 28 p28
  have w243 := sound 243 p243
  have w39 := sound 39 p39
  have w67 := sound 67 p67
  have w123 := sound 123 p123
  have w264 := sound 264 p264
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w283 := sound 283 p283
  have w275 := sound 275 p275
  have w86 := sound 86 p86
  have w192 := sound 192 p192
  have w204 := sound 204 p204
  have w227 := sound 227 p227
  have w98 := sound 98 p98
  have w187 := sound 187 p187
  exact residual_34293612544_0 w
    (w0.1)
    (w11.1)
    (w15.1)
    (w22.1)
    (w39.1)
    (w123.1)
    (w204.1)
    (w275.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (w98.1)
    (w187.1)
    (basis 41)
    (basis 78)
    (basis 79)
    (basis 96)
    (basis 118)

private theorem valid506 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause506 P := by
  intro p0 p7 p11 p15 p22 p28 p243 p39 p67 p123 p264 p146 p162 p283 p275 p86 p192 p204 p227 p102 p178
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w28 := sound 28 p28
  have w243 := sound 243 p243
  have w39 := sound 39 p39
  have w67 := sound 67 p67
  have w123 := sound 123 p123
  have w264 := sound 264 p264
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w283 := sound 283 p283
  have w275 := sound 275 p275
  have w86 := sound 86 p86
  have w192 := sound 192 p192
  have w204 := sound 204 p204
  have w227 := sound 227 p227
  have w102 := sound 102 p102
  have w178 := sound 178 p178
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

private theorem valid507 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause507 P := by
  intro p0 p7 p11 p15 p22 p28 p243 p39 p67 p123 p264 p146 p162 p283 p275 p86 p192 p204 p227 p102 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w28 := sound 28 p28
  have w243 := sound 243 p243
  have w39 := sound 39 p39
  have w67 := sound 67 p67
  have w123 := sound 123 p123
  have w264 := sound 264 p264
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w283 := sound 283 p283
  have w275 := sound 275 p275
  have w86 := sound 86 p86
  have w192 := sound 192 p192
  have w204 := sound 204 p204
  have w227 := sound 227 p227
  have w102 := sound 102 p102
  have w187 := sound 187 p187
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

private theorem valid508 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause508 P := by
  intro p0 p7 p11 p15 p22 p29 p192 p39 p123 p204 p275 p243 p67 p86 p146 p162 p227 p264 p283 p98 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w29 := sound 29 p29
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w243 := sound 243 p243
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w227 := sound 227 p227
  have w264 := sound 264 p264
  have w283 := sound 283 p283
  have w98 := sound 98 p98
  have w187 := sound 187 p187
  exact residual_34293612544_0 w
    (w0.1)
    (w11.1)
    (w15.1)
    (w22.1)
    (w39.1)
    (w123.1)
    (w204.1)
    (w275.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (w98.1)
    (w187.1)
    (basis 41)
    (basis 78)
    (basis 79)
    (basis 96)
    (basis 118)

private theorem valid509 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause509 P := by
  intro p0 p7 p11 p15 p22 p29 p192 p39 p123 p204 p275 p243 p67 p86 p146 p162 p227 p264 p283 p102 p178
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w29 := sound 29 p29
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w243 := sound 243 p243
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w227 := sound 227 p227
  have w264 := sound 264 p264
  have w283 := sound 283 p283
  have w102 := sound 102 p102
  have w178 := sound 178 p178
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

private theorem valid510 (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P) : Clause510 P := by
  intro p0 p7 p11 p15 p22 p29 p192 p39 p123 p204 p275 p243 p67 p86 p146 p162 p227 p264 p283 p102 p187
  have w0 := sound 0 p0
  have w7 := sound 7 p7
  have w11 := sound 11 p11
  have w15 := sound 15 p15
  have w22 := sound 22 p22
  have w29 := sound 29 p29
  have w192 := sound 192 p192
  have w39 := sound 39 p39
  have w123 := sound 123 p123
  have w204 := sound 204 p204
  have w275 := sound 275 p275
  have w243 := sound 243 p243
  have w67 := sound 67 p67
  have w86 := sound 86 p86
  have w146 := sound 146 p146
  have w162 := sound 162 p162
  have w227 := sound 227 p227
  have w264 := sound 264 p264
  have w283 := sound 283 p283
  have w102 := sound 102 p102
  have w187 := sound 187 p187
  exact residual_34293612544_1 w
    (w11.1)
    (w15.1)
    (w22.1)
    (w192.1)
    (w39.1)
    (w123.1)
    (w275.1)
    (w283.1)
    (w67.1)
    (w243.1)
    (w227.1)
    (basis 78)
    (basis 96)
    (basis 97)

/-- This real order-and-edge-weight model for chamber 34293612544 has no solution. -/
theorem no_model (w : EdgeWeights) (P : Nat → Prop) (basis : HasBase w)
    (sound : SoundChoices w P)
    (five1 : Clause1 P)
    (five2 : Clause2 P)
    (five3 : Clause3 P)
    (five4 : Clause4 P)
    (five5 : Clause5 P)
    (five6 : Clause6 P)
    (five7 : Clause7 P)
    (five8 : Clause8 P)
    (five9 : Clause9 P)
    (five10 : Clause10 P)
    (five11 : Clause11 P)
    (five12 : Clause12 P)
    (five13 : Clause13 P)
    (five14 : Clause14 P)
    (five15 : Clause15 P)
    (five16 : Clause16 P)
    (five17 : Clause17 P)
    (five18 : Clause18 P)
    (five19 : Clause19 P)
    (five20 : Clause20 P)
    (five21 : Clause21 P)
    : False := by
  exact no_assignment P
    five1
    five2
    five3
    five4
    five5
    five6
    five7
    five8
    five9
    five10
    five11
    five12
    five13
    five14
    five15
    five16
    five17
    five18
    five19
    five20
    five21
    (valid22 w P basis sound)
    (valid23 w P basis sound)
    (valid24 w P basis sound)
    (valid25 w P basis sound)
    (valid26 w P basis sound)
    (valid27 w P basis sound)
    (valid28 w P basis sound)
    (valid29 w P basis sound)
    (valid30 w P basis sound)
    (valid31 w P basis sound)
    (valid32 w P basis sound)
    (valid33 w P basis sound)
    (valid34 w P basis sound)
    (valid35 w P basis sound)
    (valid36 w P basis sound)
    (valid37 w P basis sound)
    (valid38 w P basis sound)
    (valid39 w P basis sound)
    (valid40 w P basis sound)
    (valid41 w P basis sound)
    (valid42 w P basis sound)
    (valid43 w P basis sound)
    (valid44 w P basis sound)
    (valid45 w P basis sound)
    (valid46 w P basis sound)
    (valid47 w P basis sound)
    (valid48 w P basis sound)
    (valid49 w P basis sound)
    (valid50 w P basis sound)
    (valid51 w P basis sound)
    (valid52 w P basis sound)
    (valid53 w P basis sound)
    (valid54 w P basis sound)
    (valid55 w P basis sound)
    (valid56 w P basis sound)
    (valid57 w P basis sound)
    (valid58 w P basis sound)
    (valid59 w P basis sound)
    (valid60 w P basis sound)
    (valid61 w P basis sound)
    (valid62 w P basis sound)
    (valid63 w P basis sound)
    (valid64 w P basis sound)
    (valid65 w P basis sound)
    (valid66 w P basis sound)
    (valid67 w P basis sound)
    (valid68 w P basis sound)
    (valid69 w P basis sound)
    (valid70 w P basis sound)
    (valid71 w P basis sound)
    (valid72 w P basis sound)
    (valid73 w P basis sound)
    (valid74 w P basis sound)
    (valid75 w P basis sound)
    (valid76 w P basis sound)
    (valid77 w P basis sound)
    (valid78 w P basis sound)
    (valid79 w P basis sound)
    (valid80 w P basis sound)
    (valid81 w P basis sound)
    (valid82 w P basis sound)
    (valid83 w P basis sound)
    (valid84 w P basis sound)
    (valid85 w P basis sound)
    (valid86 w P basis sound)
    (valid87 w P basis sound)
    (valid88 w P basis sound)
    (valid89 w P basis sound)
    (valid90 w P basis sound)
    (valid91 w P basis sound)
    (valid92 w P basis sound)
    (valid93 w P basis sound)
    (valid94 w P basis sound)
    (valid95 w P basis sound)
    (valid96 w P basis sound)
    (valid97 w P basis sound)
    (valid98 w P basis sound)
    (valid99 w P basis sound)
    (valid100 w P basis sound)
    (valid101 w P basis sound)
    (valid102 w P basis sound)
    (valid103 w P basis sound)
    (valid104 w P basis sound)
    (valid105 w P basis sound)
    (valid106 w P basis sound)
    (valid107 w P basis sound)
    (valid108 w P basis sound)
    (valid109 w P basis sound)
    (valid110 w P basis sound)
    (valid111 w P basis sound)
    (valid112 w P basis sound)
    (valid113 w P basis sound)
    (valid114 w P basis sound)
    (valid115 w P basis sound)
    (valid116 w P basis sound)
    (valid117 w P basis sound)
    (valid118 w P basis sound)
    (valid119 w P basis sound)
    (valid120 w P basis sound)
    (valid121 w P basis sound)
    (valid122 w P basis sound)
    (valid123 w P basis sound)
    (valid124 w P basis sound)
    (valid125 w P basis sound)
    (valid126 w P basis sound)
    (valid127 w P basis sound)
    (valid128 w P basis sound)
    (valid129 w P basis sound)
    (valid130 w P basis sound)
    (valid131 w P basis sound)
    (valid132 w P basis sound)
    (valid133 w P basis sound)
    (valid134 w P basis sound)
    (valid135 w P basis sound)
    (valid136 w P basis sound)
    (valid137 w P basis sound)
    (valid138 w P basis sound)
    (valid139 w P basis sound)
    (valid140 w P basis sound)
    (valid141 w P basis sound)
    (valid142 w P basis sound)
    (valid143 w P basis sound)
    (valid144 w P basis sound)
    (valid145 w P basis sound)
    (valid146 w P basis sound)
    (valid147 w P basis sound)
    (valid148 w P basis sound)
    (valid149 w P basis sound)
    (valid150 w P basis sound)
    (valid151 w P basis sound)
    (valid152 w P basis sound)
    (valid153 w P basis sound)
    (valid154 w P basis sound)
    (valid155 w P basis sound)
    (valid156 w P basis sound)
    (valid157 w P basis sound)
    (valid158 w P basis sound)
    (valid159 w P basis sound)
    (valid160 w P basis sound)
    (valid161 w P basis sound)
    (valid162 w P basis sound)
    (valid163 w P basis sound)
    (valid164 w P basis sound)
    (valid165 w P basis sound)
    (valid166 w P basis sound)
    (valid167 w P basis sound)
    (valid168 w P basis sound)
    (valid169 w P basis sound)
    (valid170 w P basis sound)
    (valid171 w P basis sound)
    (valid172 w P basis sound)
    (valid173 w P basis sound)
    (valid174 w P basis sound)
    (valid175 w P basis sound)
    (valid176 w P basis sound)
    (valid177 w P basis sound)
    (valid178 w P basis sound)
    (valid179 w P basis sound)
    (valid180 w P basis sound)
    (valid181 w P basis sound)
    (valid182 w P basis sound)
    (valid183 w P basis sound)
    (valid184 w P basis sound)
    (valid185 w P basis sound)
    (valid186 w P basis sound)
    (valid187 w P basis sound)
    (valid188 w P basis sound)
    (valid189 w P basis sound)
    (valid190 w P basis sound)
    (valid191 w P basis sound)
    (valid192 w P basis sound)
    (valid193 w P basis sound)
    (valid194 w P basis sound)
    (valid195 w P basis sound)
    (valid196 w P basis sound)
    (valid197 w P basis sound)
    (valid198 w P basis sound)
    (valid199 w P basis sound)
    (valid200 w P basis sound)
    (valid201 w P basis sound)
    (valid202 w P basis sound)
    (valid203 w P basis sound)
    (valid204 w P basis sound)
    (valid205 w P basis sound)
    (valid206 w P basis sound)
    (valid207 w P basis sound)
    (valid208 w P basis sound)
    (valid209 w P basis sound)
    (valid210 w P basis sound)
    (valid211 w P basis sound)
    (valid212 w P basis sound)
    (valid213 w P basis sound)
    (valid214 w P basis sound)
    (valid215 w P basis sound)
    (valid216 w P basis sound)
    (valid217 w P basis sound)
    (valid218 w P basis sound)
    (valid219 w P basis sound)
    (valid220 w P basis sound)
    (valid221 w P basis sound)
    (valid222 w P basis sound)
    (valid223 w P basis sound)
    (valid224 w P basis sound)
    (valid225 w P basis sound)
    (valid226 w P basis sound)
    (valid227 w P basis sound)
    (valid228 w P basis sound)
    (valid229 w P basis sound)
    (valid230 w P basis sound)
    (valid231 w P basis sound)
    (valid232 w P basis sound)
    (valid233 w P basis sound)
    (valid234 w P basis sound)
    (valid235 w P basis sound)
    (valid236 w P basis sound)
    (valid237 w P basis sound)
    (valid238 w P basis sound)
    (valid239 w P basis sound)
    (valid240 w P basis sound)
    (valid241 w P basis sound)
    (valid242 w P basis sound)
    (valid243 w P basis sound)
    (valid244 w P basis sound)
    (valid245 w P basis sound)
    (valid246 w P basis sound)
    (valid247 w P basis sound)
    (valid248 w P basis sound)
    (valid249 w P basis sound)
    (valid250 w P basis sound)
    (valid251 w P basis sound)
    (valid252 w P basis sound)
    (valid253 w P basis sound)
    (valid254 w P basis sound)
    (valid255 w P basis sound)
    (valid256 w P basis sound)
    (valid257 w P basis sound)
    (valid258 w P basis sound)
    (valid259 w P basis sound)
    (valid260 w P basis sound)
    (valid261 w P basis sound)
    (valid262 w P basis sound)
    (valid263 w P basis sound)
    (valid264 w P basis sound)
    (valid265 w P basis sound)
    (valid266 w P basis sound)
    (valid267 w P basis sound)
    (valid268 w P basis sound)
    (valid269 w P basis sound)
    (valid270 w P basis sound)
    (valid271 w P basis sound)
    (valid272 w P basis sound)
    (valid273 w P basis sound)
    (valid274 w P basis sound)
    (valid275 w P basis sound)
    (valid276 w P basis sound)
    (valid277 w P basis sound)
    (valid278 w P basis sound)
    (valid279 w P basis sound)
    (valid280 w P basis sound)
    (valid281 w P basis sound)
    (valid282 w P basis sound)
    (valid283 w P basis sound)
    (valid284 w P basis sound)
    (valid285 w P basis sound)
    (valid286 w P basis sound)
    (valid287 w P basis sound)
    (valid288 w P basis sound)
    (valid289 w P basis sound)
    (valid290 w P basis sound)
    (valid291 w P basis sound)
    (valid292 w P basis sound)
    (valid293 w P basis sound)
    (valid294 w P basis sound)
    (valid295 w P basis sound)
    (valid296 w P basis sound)
    (valid297 w P basis sound)
    (valid298 w P basis sound)
    (valid299 w P basis sound)
    (valid300 w P basis sound)
    (valid301 w P basis sound)
    (valid302 w P basis sound)
    (valid303 w P basis sound)
    (valid304 w P basis sound)
    (valid305 w P basis sound)
    (valid306 w P basis sound)
    (valid307 w P basis sound)
    (valid308 w P basis sound)
    (valid309 w P basis sound)
    (valid310 w P basis sound)
    (valid311 w P basis sound)
    (valid312 w P basis sound)
    (valid313 w P basis sound)
    (valid314 w P basis sound)
    (valid315 w P basis sound)
    (valid316 w P basis sound)
    (valid317 w P basis sound)
    (valid318 w P basis sound)
    (valid319 w P basis sound)
    (valid320 w P basis sound)
    (valid321 w P basis sound)
    (valid322 w P basis sound)
    (valid323 w P basis sound)
    (valid324 w P basis sound)
    (valid325 w P basis sound)
    (valid326 w P basis sound)
    (valid327 w P basis sound)
    (valid328 w P basis sound)
    (valid329 w P basis sound)
    (valid330 w P basis sound)
    (valid331 w P basis sound)
    (valid332 w P basis sound)
    (valid333 w P basis sound)
    (valid334 w P basis sound)
    (valid335 w P basis sound)
    (valid336 w P basis sound)
    (valid337 w P basis sound)
    (valid338 w P basis sound)
    (valid339 w P basis sound)
    (valid340 w P basis sound)
    (valid341 w P basis sound)
    (valid342 w P basis sound)
    (valid343 w P basis sound)
    (valid344 w P basis sound)
    (valid345 w P basis sound)
    (valid346 w P basis sound)
    (valid347 w P basis sound)
    (valid348 w P basis sound)
    (valid349 w P basis sound)
    (valid350 w P basis sound)
    (valid351 w P basis sound)
    (valid352 w P basis sound)
    (valid353 w P basis sound)
    (valid354 w P basis sound)
    (valid355 w P basis sound)
    (valid356 w P basis sound)
    (valid357 w P basis sound)
    (valid358 w P basis sound)
    (valid359 w P basis sound)
    (valid360 w P basis sound)
    (valid361 w P basis sound)
    (valid362 w P basis sound)
    (valid363 w P basis sound)
    (valid364 w P basis sound)
    (valid365 w P basis sound)
    (valid366 w P basis sound)
    (valid367 w P basis sound)
    (valid368 w P basis sound)
    (valid369 w P basis sound)
    (valid370 w P basis sound)
    (valid371 w P basis sound)
    (valid372 w P basis sound)
    (valid373 w P basis sound)
    (valid374 w P basis sound)
    (valid375 w P basis sound)
    (valid376 w P basis sound)
    (valid377 w P basis sound)
    (valid378 w P basis sound)
    (valid379 w P basis sound)
    (valid380 w P basis sound)
    (valid381 w P basis sound)
    (valid382 w P basis sound)
    (valid383 w P basis sound)
    (valid384 w P basis sound)
    (valid385 w P basis sound)
    (valid386 w P basis sound)
    (valid387 w P basis sound)
    (valid388 w P basis sound)
    (valid389 w P basis sound)
    (valid390 w P basis sound)
    (valid391 w P basis sound)
    (valid392 w P basis sound)
    (valid393 w P basis sound)
    (valid394 w P basis sound)
    (valid395 w P basis sound)
    (valid396 w P basis sound)
    (valid397 w P basis sound)
    (valid398 w P basis sound)
    (valid399 w P basis sound)
    (valid400 w P basis sound)
    (valid401 w P basis sound)
    (valid402 w P basis sound)
    (valid403 w P basis sound)
    (valid404 w P basis sound)
    (valid405 w P basis sound)
    (valid406 w P basis sound)
    (valid407 w P basis sound)
    (valid408 w P basis sound)
    (valid409 w P basis sound)
    (valid410 w P basis sound)
    (valid411 w P basis sound)
    (valid412 w P basis sound)
    (valid413 w P basis sound)
    (valid414 w P basis sound)
    (valid415 w P basis sound)
    (valid416 w P basis sound)
    (valid417 w P basis sound)
    (valid418 w P basis sound)
    (valid419 w P basis sound)
    (valid420 w P basis sound)
    (valid421 w P basis sound)
    (valid422 w P basis sound)
    (valid423 w P basis sound)
    (valid424 w P basis sound)
    (valid425 w P basis sound)
    (valid426 w P basis sound)
    (valid427 w P basis sound)
    (valid428 w P basis sound)
    (valid429 w P basis sound)
    (valid430 w P basis sound)
    (valid431 w P basis sound)
    (valid432 w P basis sound)
    (valid433 w P basis sound)
    (valid434 w P basis sound)
    (valid435 w P basis sound)
    (valid436 w P basis sound)
    (valid437 w P basis sound)
    (valid438 w P basis sound)
    (valid439 w P basis sound)
    (valid440 w P basis sound)
    (valid441 w P basis sound)
    (valid442 w P basis sound)
    (valid443 w P basis sound)
    (valid444 w P basis sound)
    (valid445 w P basis sound)
    (valid446 w P basis sound)
    (valid447 w P basis sound)
    (valid448 w P basis sound)
    (valid449 w P basis sound)
    (valid450 w P basis sound)
    (valid451 w P basis sound)
    (valid452 w P basis sound)
    (valid453 w P basis sound)
    (valid454 w P basis sound)
    (valid455 w P basis sound)
    (valid456 w P basis sound)
    (valid457 w P basis sound)
    (valid458 w P basis sound)
    (valid459 w P basis sound)
    (valid460 w P basis sound)
    (valid461 w P basis sound)
    (valid462 w P basis sound)
    (valid463 w P basis sound)
    (valid464 w P basis sound)
    (valid465 w P basis sound)
    (valid466 w P basis sound)
    (valid467 w P basis sound)
    (valid468 w P basis sound)
    (valid469 w P basis sound)
    (valid470 w P basis sound)
    (valid471 w P basis sound)
    (valid472 w P basis sound)
    (valid473 w P basis sound)
    (valid474 w P basis sound)
    (valid475 w P basis sound)
    (valid476 w P basis sound)
    (valid477 w P basis sound)
    (valid478 w P basis sound)
    (valid479 w P basis sound)
    (valid480 w P basis sound)
    (valid481 w P basis sound)
    (valid482 w P basis sound)
    (valid483 w P basis sound)
    (valid484 w P basis sound)
    (valid485 w P basis sound)
    (valid486 w P basis sound)
    (valid487 w P basis sound)
    (valid488 w P basis sound)
    (valid489 w P basis sound)
    (valid490 w P basis sound)
    (valid491 w P basis sound)
    (valid492 w P basis sound)
    (valid493 w P basis sound)
    (valid494 w P basis sound)
    (valid495 w P basis sound)
    (valid496 w P basis sound)
    (valid497 w P basis sound)
    (valid498 w P basis sound)
    (valid499 w P basis sound)
    (valid500 w P basis sound)
    (valid501 w P basis sound)
    (valid502 w P basis sound)
    (valid503 w P basis sound)
    (valid504 w P basis sound)
    (valid505 w P basis sound)
    (valid506 w P basis sound)
    (valid507 w P basis sound)
    (valid508 w P basis sound)
    (valid509 w P basis sound)
    (valid510 w P basis sound)

/-- The allowed collision witnesses on one of the 21 five-subsets. Each
witness includes its pair equality and the six strict consequences at other apexes. -/
def WindowBad (w : EdgeWeights) : Nat → Prop
  | 0 => OptionHolds w 0 ∨ OptionHolds w 1 ∨ OptionHolds w 2 ∨ OptionHolds w 3 ∨ OptionHolds w 4
  | 1 => OptionHolds w 5 ∨ OptionHolds w 6 ∨ OptionHolds w 7 ∨ OptionHolds w 8 ∨ OptionHolds w 9
  | 2 => OptionHolds w 10 ∨ OptionHolds w 11 ∨ OptionHolds w 12 ∨ OptionHolds w 13 ∨ OptionHolds w 14
  | 3 => OptionHolds w 15 ∨ OptionHolds w 16 ∨ OptionHolds w 17 ∨ OptionHolds w 18 ∨ OptionHolds w 19
  | 4 => OptionHolds w 20 ∨ OptionHolds w 21 ∨ OptionHolds w 22 ∨ OptionHolds w 23 ∨ OptionHolds w 24
  | 5 => OptionHolds w 25 ∨ OptionHolds w 26 ∨ OptionHolds w 27 ∨ OptionHolds w 28 ∨ OptionHolds w 29
  | 6 => OptionHolds w 30 ∨ OptionHolds w 31 ∨ OptionHolds w 32 ∨ OptionHolds w 33 ∨ OptionHolds w 34 ∨ OptionHolds w 35 ∨ OptionHolds w 36 ∨ OptionHolds w 37 ∨ OptionHolds w 38 ∨ OptionHolds w 39 ∨ OptionHolds w 40 ∨ OptionHolds w 41 ∨ OptionHolds w 42 ∨ OptionHolds w 43 ∨ OptionHolds w 44 ∨ OptionHolds w 45 ∨ OptionHolds w 46 ∨ OptionHolds w 47 ∨ OptionHolds w 48 ∨ OptionHolds w 49
  | 7 => OptionHolds w 50 ∨ OptionHolds w 51 ∨ OptionHolds w 52 ∨ OptionHolds w 53 ∨ OptionHolds w 54 ∨ OptionHolds w 55 ∨ OptionHolds w 56 ∨ OptionHolds w 57 ∨ OptionHolds w 58 ∨ OptionHolds w 59 ∨ OptionHolds w 60 ∨ OptionHolds w 61 ∨ OptionHolds w 62 ∨ OptionHolds w 63 ∨ OptionHolds w 64 ∨ OptionHolds w 65 ∨ OptionHolds w 66 ∨ OptionHolds w 67 ∨ OptionHolds w 68 ∨ OptionHolds w 69
  | 8 => OptionHolds w 70 ∨ OptionHolds w 71 ∨ OptionHolds w 72 ∨ OptionHolds w 73 ∨ OptionHolds w 74 ∨ OptionHolds w 75 ∨ OptionHolds w 76 ∨ OptionHolds w 77 ∨ OptionHolds w 78 ∨ OptionHolds w 79 ∨ OptionHolds w 80 ∨ OptionHolds w 81 ∨ OptionHolds w 82 ∨ OptionHolds w 83 ∨ OptionHolds w 84 ∨ OptionHolds w 85 ∨ OptionHolds w 86 ∨ OptionHolds w 87 ∨ OptionHolds w 88 ∨ OptionHolds w 89
  | 9 => OptionHolds w 90 ∨ OptionHolds w 91 ∨ OptionHolds w 92 ∨ OptionHolds w 93 ∨ OptionHolds w 94 ∨ OptionHolds w 95 ∨ OptionHolds w 96 ∨ OptionHolds w 97 ∨ OptionHolds w 98 ∨ OptionHolds w 99 ∨ OptionHolds w 100 ∨ OptionHolds w 101 ∨ OptionHolds w 102 ∨ OptionHolds w 103 ∨ OptionHolds w 104 ∨ OptionHolds w 105 ∨ OptionHolds w 106 ∨ OptionHolds w 107 ∨ OptionHolds w 108 ∨ OptionHolds w 109
  | 10 => OptionHolds w 110 ∨ OptionHolds w 111 ∨ OptionHolds w 112 ∨ OptionHolds w 113 ∨ OptionHolds w 114 ∨ OptionHolds w 115 ∨ OptionHolds w 116 ∨ OptionHolds w 117 ∨ OptionHolds w 118 ∨ OptionHolds w 119 ∨ OptionHolds w 120 ∨ OptionHolds w 121 ∨ OptionHolds w 122 ∨ OptionHolds w 123 ∨ OptionHolds w 124 ∨ OptionHolds w 125 ∨ OptionHolds w 126 ∨ OptionHolds w 127 ∨ OptionHolds w 128 ∨ OptionHolds w 129
  | 11 => OptionHolds w 130 ∨ OptionHolds w 131 ∨ OptionHolds w 132 ∨ OptionHolds w 133 ∨ OptionHolds w 134 ∨ OptionHolds w 135 ∨ OptionHolds w 136 ∨ OptionHolds w 137 ∨ OptionHolds w 138 ∨ OptionHolds w 139 ∨ OptionHolds w 140 ∨ OptionHolds w 141 ∨ OptionHolds w 142 ∨ OptionHolds w 143 ∨ OptionHolds w 144 ∨ OptionHolds w 145 ∨ OptionHolds w 146 ∨ OptionHolds w 147 ∨ OptionHolds w 148 ∨ OptionHolds w 149
  | 12 => OptionHolds w 150 ∨ OptionHolds w 151 ∨ OptionHolds w 152 ∨ OptionHolds w 153 ∨ OptionHolds w 154 ∨ OptionHolds w 155 ∨ OptionHolds w 156 ∨ OptionHolds w 157 ∨ OptionHolds w 158 ∨ OptionHolds w 159 ∨ OptionHolds w 160 ∨ OptionHolds w 161 ∨ OptionHolds w 162 ∨ OptionHolds w 163 ∨ OptionHolds w 164 ∨ OptionHolds w 165 ∨ OptionHolds w 166 ∨ OptionHolds w 167 ∨ OptionHolds w 168 ∨ OptionHolds w 169
  | 13 => OptionHolds w 170 ∨ OptionHolds w 171 ∨ OptionHolds w 172 ∨ OptionHolds w 173 ∨ OptionHolds w 174 ∨ OptionHolds w 175 ∨ OptionHolds w 176 ∨ OptionHolds w 177 ∨ OptionHolds w 178 ∨ OptionHolds w 179 ∨ OptionHolds w 180 ∨ OptionHolds w 181 ∨ OptionHolds w 182 ∨ OptionHolds w 183 ∨ OptionHolds w 184 ∨ OptionHolds w 185 ∨ OptionHolds w 186 ∨ OptionHolds w 187 ∨ OptionHolds w 188 ∨ OptionHolds w 189
  | 14 => OptionHolds w 190 ∨ OptionHolds w 191 ∨ OptionHolds w 192 ∨ OptionHolds w 193 ∨ OptionHolds w 194
  | 15 => OptionHolds w 195 ∨ OptionHolds w 196 ∨ OptionHolds w 197 ∨ OptionHolds w 198 ∨ OptionHolds w 199 ∨ OptionHolds w 200 ∨ OptionHolds w 201 ∨ OptionHolds w 202 ∨ OptionHolds w 203 ∨ OptionHolds w 204 ∨ OptionHolds w 205 ∨ OptionHolds w 206 ∨ OptionHolds w 207 ∨ OptionHolds w 208 ∨ OptionHolds w 209 ∨ OptionHolds w 210 ∨ OptionHolds w 211 ∨ OptionHolds w 212 ∨ OptionHolds w 213 ∨ OptionHolds w 214
  | 16 => OptionHolds w 215 ∨ OptionHolds w 216 ∨ OptionHolds w 217 ∨ OptionHolds w 218 ∨ OptionHolds w 219 ∨ OptionHolds w 220 ∨ OptionHolds w 221 ∨ OptionHolds w 222 ∨ OptionHolds w 223 ∨ OptionHolds w 224 ∨ OptionHolds w 225 ∨ OptionHolds w 226 ∨ OptionHolds w 227 ∨ OptionHolds w 228 ∨ OptionHolds w 229 ∨ OptionHolds w 230 ∨ OptionHolds w 231 ∨ OptionHolds w 232 ∨ OptionHolds w 233 ∨ OptionHolds w 234
  | 17 => OptionHolds w 235 ∨ OptionHolds w 236 ∨ OptionHolds w 237 ∨ OptionHolds w 238 ∨ OptionHolds w 239 ∨ OptionHolds w 240 ∨ OptionHolds w 241 ∨ OptionHolds w 242 ∨ OptionHolds w 243 ∨ OptionHolds w 244 ∨ OptionHolds w 245 ∨ OptionHolds w 246 ∨ OptionHolds w 247 ∨ OptionHolds w 248 ∨ OptionHolds w 249 ∨ OptionHolds w 250 ∨ OptionHolds w 251 ∨ OptionHolds w 252 ∨ OptionHolds w 253 ∨ OptionHolds w 254
  | 18 => OptionHolds w 255 ∨ OptionHolds w 256 ∨ OptionHolds w 257 ∨ OptionHolds w 258 ∨ OptionHolds w 259 ∨ OptionHolds w 260 ∨ OptionHolds w 261 ∨ OptionHolds w 262 ∨ OptionHolds w 263 ∨ OptionHolds w 264 ∨ OptionHolds w 265 ∨ OptionHolds w 266 ∨ OptionHolds w 267 ∨ OptionHolds w 268 ∨ OptionHolds w 269 ∨ OptionHolds w 270 ∨ OptionHolds w 271 ∨ OptionHolds w 272 ∨ OptionHolds w 273 ∨ OptionHolds w 274
  | 19 => OptionHolds w 275 ∨ OptionHolds w 276 ∨ OptionHolds w 277 ∨ OptionHolds w 278 ∨ OptionHolds w 279
  | 20 => OptionHolds w 280 ∨ OptionHolds w 281 ∨ OptionHolds w 282 ∨ OptionHolds w 283 ∨ OptionHolds w 284
  | _ => False

/-- At least one five-subset admits none of the allowed collision witnesses. -/
theorem exists_good_window (w : EdgeWeights) (basis : HasBase w) :
    ∃ i : Fin 21, ¬WindowBad w i := by
  by_contra! allBad
  apply no_model w (OptionHolds w) basis (fun _ h => h)
  · intro n1 n2 n3 n4 n5
    have h := allBad (0 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n1 h
    · exact n2 h
    · exact n3 h
    · exact n4 h
    · exact n5 h
  · intro n6 n7 n8 n9 n10
    have h := allBad (1 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n6 h
    · exact n7 h
    · exact n8 h
    · exact n9 h
    · exact n10 h
  · intro n11 n12 n13 n14 n15
    have h := allBad (2 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n11 h
    · exact n12 h
    · exact n13 h
    · exact n14 h
    · exact n15 h
  · intro n16 n17 n18 n19 n20
    have h := allBad (3 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n16 h
    · exact n17 h
    · exact n18 h
    · exact n19 h
    · exact n20 h
  · intro n21 n22 n23 n24 n25
    have h := allBad (4 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n21 h
    · exact n22 h
    · exact n23 h
    · exact n24 h
    · exact n25 h
  · intro n26 n27 n28 n29 n30
    have h := allBad (5 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n26 h
    · exact n27 h
    · exact n28 h
    · exact n29 h
    · exact n30 h
  · intro n31 n32 n33 n34 n35 n36 n37 n38 n39 n40 n41 n42 n43 n44 n45 n46 n47 n48 n49 n50
    have h := allBad (6 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n31 h
    · exact n32 h
    · exact n33 h
    · exact n34 h
    · exact n35 h
    · exact n36 h
    · exact n37 h
    · exact n38 h
    · exact n39 h
    · exact n40 h
    · exact n41 h
    · exact n42 h
    · exact n43 h
    · exact n44 h
    · exact n45 h
    · exact n46 h
    · exact n47 h
    · exact n48 h
    · exact n49 h
    · exact n50 h
  · intro n51 n52 n53 n54 n55 n56 n57 n58 n59 n60 n61 n62 n63 n64 n65 n66 n67 n68 n69 n70
    have h := allBad (7 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n51 h
    · exact n52 h
    · exact n53 h
    · exact n54 h
    · exact n55 h
    · exact n56 h
    · exact n57 h
    · exact n58 h
    · exact n59 h
    · exact n60 h
    · exact n61 h
    · exact n62 h
    · exact n63 h
    · exact n64 h
    · exact n65 h
    · exact n66 h
    · exact n67 h
    · exact n68 h
    · exact n69 h
    · exact n70 h
  · intro n71 n72 n73 n74 n75 n76 n77 n78 n79 n80 n81 n82 n83 n84 n85 n86 n87 n88 n89 n90
    have h := allBad (8 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n71 h
    · exact n72 h
    · exact n73 h
    · exact n74 h
    · exact n75 h
    · exact n76 h
    · exact n77 h
    · exact n78 h
    · exact n79 h
    · exact n80 h
    · exact n81 h
    · exact n82 h
    · exact n83 h
    · exact n84 h
    · exact n85 h
    · exact n86 h
    · exact n87 h
    · exact n88 h
    · exact n89 h
    · exact n90 h
  · intro n91 n92 n93 n94 n95 n96 n97 n98 n99 n100 n101 n102 n103 n104 n105 n106 n107 n108 n109 n110
    have h := allBad (9 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n91 h
    · exact n92 h
    · exact n93 h
    · exact n94 h
    · exact n95 h
    · exact n96 h
    · exact n97 h
    · exact n98 h
    · exact n99 h
    · exact n100 h
    · exact n101 h
    · exact n102 h
    · exact n103 h
    · exact n104 h
    · exact n105 h
    · exact n106 h
    · exact n107 h
    · exact n108 h
    · exact n109 h
    · exact n110 h
  · intro n111 n112 n113 n114 n115 n116 n117 n118 n119 n120 n121 n122 n123 n124 n125 n126 n127 n128 n129 n130
    have h := allBad (10 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n111 h
    · exact n112 h
    · exact n113 h
    · exact n114 h
    · exact n115 h
    · exact n116 h
    · exact n117 h
    · exact n118 h
    · exact n119 h
    · exact n120 h
    · exact n121 h
    · exact n122 h
    · exact n123 h
    · exact n124 h
    · exact n125 h
    · exact n126 h
    · exact n127 h
    · exact n128 h
    · exact n129 h
    · exact n130 h
  · intro n131 n132 n133 n134 n135 n136 n137 n138 n139 n140 n141 n142 n143 n144 n145 n146 n147 n148 n149 n150
    have h := allBad (11 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n131 h
    · exact n132 h
    · exact n133 h
    · exact n134 h
    · exact n135 h
    · exact n136 h
    · exact n137 h
    · exact n138 h
    · exact n139 h
    · exact n140 h
    · exact n141 h
    · exact n142 h
    · exact n143 h
    · exact n144 h
    · exact n145 h
    · exact n146 h
    · exact n147 h
    · exact n148 h
    · exact n149 h
    · exact n150 h
  · intro n151 n152 n153 n154 n155 n156 n157 n158 n159 n160 n161 n162 n163 n164 n165 n166 n167 n168 n169 n170
    have h := allBad (12 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n151 h
    · exact n152 h
    · exact n153 h
    · exact n154 h
    · exact n155 h
    · exact n156 h
    · exact n157 h
    · exact n158 h
    · exact n159 h
    · exact n160 h
    · exact n161 h
    · exact n162 h
    · exact n163 h
    · exact n164 h
    · exact n165 h
    · exact n166 h
    · exact n167 h
    · exact n168 h
    · exact n169 h
    · exact n170 h
  · intro n171 n172 n173 n174 n175 n176 n177 n178 n179 n180 n181 n182 n183 n184 n185 n186 n187 n188 n189 n190
    have h := allBad (13 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n171 h
    · exact n172 h
    · exact n173 h
    · exact n174 h
    · exact n175 h
    · exact n176 h
    · exact n177 h
    · exact n178 h
    · exact n179 h
    · exact n180 h
    · exact n181 h
    · exact n182 h
    · exact n183 h
    · exact n184 h
    · exact n185 h
    · exact n186 h
    · exact n187 h
    · exact n188 h
    · exact n189 h
    · exact n190 h
  · intro n191 n192 n193 n194 n195
    have h := allBad (14 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n191 h
    · exact n192 h
    · exact n193 h
    · exact n194 h
    · exact n195 h
  · intro n196 n197 n198 n199 n200 n201 n202 n203 n204 n205 n206 n207 n208 n209 n210 n211 n212 n213 n214 n215
    have h := allBad (15 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n196 h
    · exact n197 h
    · exact n198 h
    · exact n199 h
    · exact n200 h
    · exact n201 h
    · exact n202 h
    · exact n203 h
    · exact n204 h
    · exact n205 h
    · exact n206 h
    · exact n207 h
    · exact n208 h
    · exact n209 h
    · exact n210 h
    · exact n211 h
    · exact n212 h
    · exact n213 h
    · exact n214 h
    · exact n215 h
  · intro n216 n217 n218 n219 n220 n221 n222 n223 n224 n225 n226 n227 n228 n229 n230 n231 n232 n233 n234 n235
    have h := allBad (16 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n216 h
    · exact n217 h
    · exact n218 h
    · exact n219 h
    · exact n220 h
    · exact n221 h
    · exact n222 h
    · exact n223 h
    · exact n224 h
    · exact n225 h
    · exact n226 h
    · exact n227 h
    · exact n228 h
    · exact n229 h
    · exact n230 h
    · exact n231 h
    · exact n232 h
    · exact n233 h
    · exact n234 h
    · exact n235 h
  · intro n236 n237 n238 n239 n240 n241 n242 n243 n244 n245 n246 n247 n248 n249 n250 n251 n252 n253 n254 n255
    have h := allBad (17 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n236 h
    · exact n237 h
    · exact n238 h
    · exact n239 h
    · exact n240 h
    · exact n241 h
    · exact n242 h
    · exact n243 h
    · exact n244 h
    · exact n245 h
    · exact n246 h
    · exact n247 h
    · exact n248 h
    · exact n249 h
    · exact n250 h
    · exact n251 h
    · exact n252 h
    · exact n253 h
    · exact n254 h
    · exact n255 h
  · intro n256 n257 n258 n259 n260 n261 n262 n263 n264 n265 n266 n267 n268 n269 n270 n271 n272 n273 n274 n275
    have h := allBad (18 : Fin 21)
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    · exact n256 h
    · exact n257 h
    · exact n258 h
    · exact n259 h
    · exact n260 h
    · exact n261 h
    · exact n262 h
    · exact n263 h
    · exact n264 h
    · exact n265 h
    · exact n266 h
    · exact n267 h
    · exact n268 h
    · exact n269 h
    · exact n270 h
    · exact n271 h
    · exact n272 h
    · exact n273 h
    · exact n274 h
    · exact n275 h
  · intro n276 n277 n278 n279 n280
    have h := allBad (19 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n276 h
    · exact n277 h
    · exact n278 h
    · exact n279 h
    · exact n280 h
  · intro n281 n282 n283 n284 n285
    have h := allBad (20 : Fin 21)
    rcases h with h | h | h | h | h
    · exact n281 h
    · exact n282 h
    · exact n283 h
    · exact n284 h
    · exact n285 h

#print axioms no_model
#print axioms exists_good_window
end E827Upper.Chamber34293612544
