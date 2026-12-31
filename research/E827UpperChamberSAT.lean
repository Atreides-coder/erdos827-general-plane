import Init.Classical

/-! Propositional coverage of sign chamber 34293612544. The original clauses are a
curried encoding of disjunctions of signed literals. Each learned clause is proved
by ordinary unit propagation reconstructed from the CaDiCaL LRAT hints.
Only natural-deduction proof terms occur below. -/
namespace E827Upper.Chamber34293612544
set_option maxRecDepth 10000
set_option linter.unusedVariables false

def Clause1 (P : Nat → Prop) : Prop := ¬ P 0 → ¬ P 1 → ¬ P 2 → ¬ P 3 → ¬ P 4 → False
def Clause2 (P : Nat → Prop) : Prop := ¬ P 5 → ¬ P 6 → ¬ P 7 → ¬ P 8 → ¬ P 9 → False
def Clause3 (P : Nat → Prop) : Prop := ¬ P 10 → ¬ P 11 → ¬ P 12 → ¬ P 13 → ¬ P 14 → False
def Clause4 (P : Nat → Prop) : Prop := ¬ P 15 → ¬ P 16 → ¬ P 17 → ¬ P 18 → ¬ P 19 → False
def Clause5 (P : Nat → Prop) : Prop := ¬ P 20 → ¬ P 21 → ¬ P 22 → ¬ P 23 → ¬ P 24 → False
def Clause6 (P : Nat → Prop) : Prop := ¬ P 25 → ¬ P 26 → ¬ P 27 → ¬ P 28 → ¬ P 29 → False
def Clause7 (P : Nat → Prop) : Prop := ¬ P 30 → ¬ P 31 → ¬ P 32 → ¬ P 33 → ¬ P 34 → ¬ P 35 → ¬ P 36 → ¬ P 37 → ¬ P 38 → ¬ P 39 → ¬ P 40 → ¬ P 41 → ¬ P 42 → ¬ P 43 → ¬ P 44 → ¬ P 45 → ¬ P 46 → ¬ P 47 → ¬ P 48 → ¬ P 49 → False
def Clause8 (P : Nat → Prop) : Prop := ¬ P 50 → ¬ P 51 → ¬ P 52 → ¬ P 53 → ¬ P 54 → ¬ P 55 → ¬ P 56 → ¬ P 57 → ¬ P 58 → ¬ P 59 → ¬ P 60 → ¬ P 61 → ¬ P 62 → ¬ P 63 → ¬ P 64 → ¬ P 65 → ¬ P 66 → ¬ P 67 → ¬ P 68 → ¬ P 69 → False
def Clause9 (P : Nat → Prop) : Prop := ¬ P 70 → ¬ P 71 → ¬ P 72 → ¬ P 73 → ¬ P 74 → ¬ P 75 → ¬ P 76 → ¬ P 77 → ¬ P 78 → ¬ P 79 → ¬ P 80 → ¬ P 81 → ¬ P 82 → ¬ P 83 → ¬ P 84 → ¬ P 85 → ¬ P 86 → ¬ P 87 → ¬ P 88 → ¬ P 89 → False
def Clause10 (P : Nat → Prop) : Prop := ¬ P 90 → ¬ P 91 → ¬ P 92 → ¬ P 93 → ¬ P 94 → ¬ P 95 → ¬ P 96 → ¬ P 97 → ¬ P 98 → ¬ P 99 → ¬ P 100 → ¬ P 101 → ¬ P 102 → ¬ P 103 → ¬ P 104 → ¬ P 105 → ¬ P 106 → ¬ P 107 → ¬ P 108 → ¬ P 109 → False
def Clause11 (P : Nat → Prop) : Prop := ¬ P 110 → ¬ P 111 → ¬ P 112 → ¬ P 113 → ¬ P 114 → ¬ P 115 → ¬ P 116 → ¬ P 117 → ¬ P 118 → ¬ P 119 → ¬ P 120 → ¬ P 121 → ¬ P 122 → ¬ P 123 → ¬ P 124 → ¬ P 125 → ¬ P 126 → ¬ P 127 → ¬ P 128 → ¬ P 129 → False
def Clause12 (P : Nat → Prop) : Prop := ¬ P 130 → ¬ P 131 → ¬ P 132 → ¬ P 133 → ¬ P 134 → ¬ P 135 → ¬ P 136 → ¬ P 137 → ¬ P 138 → ¬ P 139 → ¬ P 140 → ¬ P 141 → ¬ P 142 → ¬ P 143 → ¬ P 144 → ¬ P 145 → ¬ P 146 → ¬ P 147 → ¬ P 148 → ¬ P 149 → False
def Clause13 (P : Nat → Prop) : Prop := ¬ P 150 → ¬ P 151 → ¬ P 152 → ¬ P 153 → ¬ P 154 → ¬ P 155 → ¬ P 156 → ¬ P 157 → ¬ P 158 → ¬ P 159 → ¬ P 160 → ¬ P 161 → ¬ P 162 → ¬ P 163 → ¬ P 164 → ¬ P 165 → ¬ P 166 → ¬ P 167 → ¬ P 168 → ¬ P 169 → False
def Clause14 (P : Nat → Prop) : Prop := ¬ P 170 → ¬ P 171 → ¬ P 172 → ¬ P 173 → ¬ P 174 → ¬ P 175 → ¬ P 176 → ¬ P 177 → ¬ P 178 → ¬ P 179 → ¬ P 180 → ¬ P 181 → ¬ P 182 → ¬ P 183 → ¬ P 184 → ¬ P 185 → ¬ P 186 → ¬ P 187 → ¬ P 188 → ¬ P 189 → False
def Clause15 (P : Nat → Prop) : Prop := ¬ P 190 → ¬ P 191 → ¬ P 192 → ¬ P 193 → ¬ P 194 → False
def Clause16 (P : Nat → Prop) : Prop := ¬ P 195 → ¬ P 196 → ¬ P 197 → ¬ P 198 → ¬ P 199 → ¬ P 200 → ¬ P 201 → ¬ P 202 → ¬ P 203 → ¬ P 204 → ¬ P 205 → ¬ P 206 → ¬ P 207 → ¬ P 208 → ¬ P 209 → ¬ P 210 → ¬ P 211 → ¬ P 212 → ¬ P 213 → ¬ P 214 → False
def Clause17 (P : Nat → Prop) : Prop := ¬ P 215 → ¬ P 216 → ¬ P 217 → ¬ P 218 → ¬ P 219 → ¬ P 220 → ¬ P 221 → ¬ P 222 → ¬ P 223 → ¬ P 224 → ¬ P 225 → ¬ P 226 → ¬ P 227 → ¬ P 228 → ¬ P 229 → ¬ P 230 → ¬ P 231 → ¬ P 232 → ¬ P 233 → ¬ P 234 → False
def Clause18 (P : Nat → Prop) : Prop := ¬ P 235 → ¬ P 236 → ¬ P 237 → ¬ P 238 → ¬ P 239 → ¬ P 240 → ¬ P 241 → ¬ P 242 → ¬ P 243 → ¬ P 244 → ¬ P 245 → ¬ P 246 → ¬ P 247 → ¬ P 248 → ¬ P 249 → ¬ P 250 → ¬ P 251 → ¬ P 252 → ¬ P 253 → ¬ P 254 → False
def Clause19 (P : Nat → Prop) : Prop := ¬ P 255 → ¬ P 256 → ¬ P 257 → ¬ P 258 → ¬ P 259 → ¬ P 260 → ¬ P 261 → ¬ P 262 → ¬ P 263 → ¬ P 264 → ¬ P 265 → ¬ P 266 → ¬ P 267 → ¬ P 268 → ¬ P 269 → ¬ P 270 → ¬ P 271 → ¬ P 272 → ¬ P 273 → ¬ P 274 → False
def Clause20 (P : Nat → Prop) : Prop := ¬ P 275 → ¬ P 276 → ¬ P 277 → ¬ P 278 → ¬ P 279 → False
def Clause21 (P : Nat → Prop) : Prop := ¬ P 280 → ¬ P 281 → ¬ P 282 → ¬ P 283 → ¬ P 284 → False
def Clause22 (P : Nat → Prop) : Prop := P 30 → False
def Clause23 (P : Nat → Prop) : Prop := P 31 → False
def Clause24 (P : Nat → Prop) : Prop := P 32 → False
def Clause25 (P : Nat → Prop) : Prop := P 33 → False
def Clause26 (P : Nat → Prop) : Prop := P 34 → False
def Clause27 (P : Nat → Prop) : Prop := P 35 → False
def Clause28 (P : Nat → Prop) : Prop := P 36 → False
def Clause29 (P : Nat → Prop) : Prop := P 37 → False
def Clause30 (P : Nat → Prop) : Prop := P 110 → False
def Clause31 (P : Nat → Prop) : Prop := P 111 → False
def Clause32 (P : Nat → Prop) : Prop := P 112 → False
def Clause33 (P : Nat → Prop) : Prop := P 113 → False
def Clause34 (P : Nat → Prop) : Prop := P 114 → False
def Clause35 (P : Nat → Prop) : Prop := P 115 → False
def Clause36 (P : Nat → Prop) : Prop := P 116 → False
def Clause37 (P : Nat → Prop) : Prop := P 117 → False
def Clause38 (P : Nat → Prop) : Prop := P 120 → False
def Clause39 (P : Nat → Prop) : Prop := P 121 → False
def Clause40 (P : Nat → Prop) : Prop := P 128 → False
def Clause41 (P : Nat → Prop) : Prop := P 129 → False
def Clause42 (P : Nat → Prop) : Prop := P 40 → False
def Clause43 (P : Nat → Prop) : Prop := P 41 → False
def Clause44 (P : Nat → Prop) : Prop := P 90 → False
def Clause45 (P : Nat → Prop) : Prop := P 91 → False
def Clause46 (P : Nat → Prop) : Prop := P 92 → False
def Clause47 (P : Nat → Prop) : Prop := P 93 → False
def Clause48 (P : Nat → Prop) : Prop := P 94 → False
def Clause49 (P : Nat → Prop) : Prop := P 95 → False
def Clause50 (P : Nat → Prop) : Prop := P 96 → False
def Clause51 (P : Nat → Prop) : Prop := P 97 → False
def Clause52 (P : Nat → Prop) : Prop := P 100 → False
def Clause53 (P : Nat → Prop) : Prop := P 101 → False
def Clause54 (P : Nat → Prop) : Prop := P 104 → False
def Clause55 (P : Nat → Prop) : Prop := P 105 → False
def Clause56 (P : Nat → Prop) : Prop := P 108 → False
def Clause57 (P : Nat → Prop) : Prop := P 109 → False
def Clause58 (P : Nat → Prop) : Prop := P 44 → False
def Clause59 (P : Nat → Prop) : Prop := P 45 → False
def Clause60 (P : Nat → Prop) : Prop := P 170 → False
def Clause61 (P : Nat → Prop) : Prop := P 171 → False
def Clause62 (P : Nat → Prop) : Prop := P 172 → False
def Clause63 (P : Nat → Prop) : Prop := P 173 → False
def Clause64 (P : Nat → Prop) : Prop := P 174 → False
def Clause65 (P : Nat → Prop) : Prop := P 175 → False
def Clause66 (P : Nat → Prop) : Prop := P 176 → False
def Clause67 (P : Nat → Prop) : Prop := P 177 → False
def Clause68 (P : Nat → Prop) : Prop := P 180 → False
def Clause69 (P : Nat → Prop) : Prop := P 181 → False
def Clause70 (P : Nat → Prop) : Prop := P 184 → False
def Clause71 (P : Nat → Prop) : Prop := P 185 → False
def Clause72 (P : Nat → Prop) : Prop := P 188 → False
def Clause73 (P : Nat → Prop) : Prop := P 189 → False
def Clause74 (P : Nat → Prop) : Prop := P 48 → False
def Clause75 (P : Nat → Prop) : Prop := P 49 → False
def Clause76 (P : Nat → Prop) : Prop := P 195 → False
def Clause77 (P : Nat → Prop) : Prop := P 196 → False
def Clause78 (P : Nat → Prop) : Prop := P 197 → False
def Clause79 (P : Nat → Prop) : Prop := P 198 → False
def Clause80 (P : Nat → Prop) : Prop := P 199 → False
def Clause81 (P : Nat → Prop) : Prop := P 200 → False
def Clause82 (P : Nat → Prop) : Prop := P 201 → False
def Clause83 (P : Nat → Prop) : Prop := P 202 → False
def Clause84 (P : Nat → Prop) : Prop := P 50 → False
def Clause85 (P : Nat → Prop) : Prop := P 54 → False
def Clause86 (P : Nat → Prop) : Prop := P 55 → False
def Clause87 (P : Nat → Prop) : Prop := P 56 → False
def Clause88 (P : Nat → Prop) : Prop := P 57 → False
def Clause89 (P : Nat → Prop) : Prop := P 64 → False
def Clause90 (P : Nat → Prop) : Prop := P 65 → False
def Clause91 (P : Nat → Prop) : Prop := P 235 → False
def Clause92 (P : Nat → Prop) : Prop := P 236 → False
def Clause93 (P : Nat → Prop) : Prop := P 237 → False
def Clause94 (P : Nat → Prop) : Prop := P 238 → False
def Clause95 (P : Nat → Prop) : Prop := P 240 → False
def Clause96 (P : Nat → Prop) : Prop := P 68 → False
def Clause97 (P : Nat → Prop) : Prop := P 69 → False
def Clause98 (P : Nat → Prop) : Prop := P 71 → False
def Clause99 (P : Nat → Prop) : Prop := P 74 → False
def Clause100 (P : Nat → Prop) : Prop := P 75 → False
def Clause101 (P : Nat → Prop) : Prop := P 76 → False
def Clause102 (P : Nat → Prop) : Prop := P 77 → False
def Clause103 (P : Nat → Prop) : Prop := P 80 → False
def Clause104 (P : Nat → Prop) : Prop := P 81 → False
def Clause105 (P : Nat → Prop) : Prop := P 85 → False
def Clause106 (P : Nat → Prop) : Prop := P 124 → False
def Clause107 (P : Nat → Prop) : Prop := P 125 → False
def Clause108 (P : Nat → Prop) : Prop := P 130 → False
def Clause109 (P : Nat → Prop) : Prop := P 131 → False
def Clause110 (P : Nat → Prop) : Prop := P 132 → False
def Clause111 (P : Nat → Prop) : Prop := P 133 → False
def Clause112 (P : Nat → Prop) : Prop := P 134 → False
def Clause113 (P : Nat → Prop) : Prop := P 135 → False
def Clause114 (P : Nat → Prop) : Prop := P 136 → False
def Clause115 (P : Nat → Prop) : Prop := P 137 → False
def Clause116 (P : Nat → Prop) : Prop := P 140 → False
def Clause117 (P : Nat → Prop) : Prop := P 141 → False
def Clause118 (P : Nat → Prop) : Prop := P 215 → False
def Clause119 (P : Nat → Prop) : Prop := P 216 → False
def Clause120 (P : Nat → Prop) : Prop := P 217 → False
def Clause121 (P : Nat → Prop) : Prop := P 218 → False
def Clause122 (P : Nat → Prop) : Prop := P 219 → False
def Clause123 (P : Nat → Prop) : Prop := P 148 → False
def Clause124 (P : Nat → Prop) : Prop := P 149 → False
def Clause125 (P : Nat → Prop) : Prop := P 52 → False
def Clause126 (P : Nat → Prop) : Prop := P 53 → False
def Clause127 (P : Nat → Prop) : Prop := P 221 → False
def Clause128 (P : Nat → Prop) : Prop := P 222 → False
def Clause129 (P : Nat → Prop) : Prop := P 241 → False
def Clause130 (P : Nat → Prop) : Prop := P 242 → False
def Clause131 (P : Nat → Prop) : Prop := P 255 → False
def Clause132 (P : Nat → Prop) : Prop := P 256 → False
def Clause133 (P : Nat → Prop) : Prop := P 257 → False
def Clause134 (P : Nat → Prop) : Prop := P 258 → False
def Clause135 (P : Nat → Prop) : Prop := P 259 → False
def Clause136 (P : Nat → Prop) : Prop := P 260 → False
def Clause137 (P : Nat → Prop) : Prop := P 261 → False
def Clause138 (P : Nat → Prop) : Prop := P 262 → False
def Clause139 (P : Nat → Prop) : Prop := P 150 → False
def Clause140 (P : Nat → Prop) : Prop := P 151 → False
def Clause141 (P : Nat → Prop) : Prop := P 154 → False
def Clause142 (P : Nat → Prop) : Prop := P 156 → False
def Clause143 (P : Nat → Prop) : Prop := P 157 → False
def Clause144 (P : Nat → Prop) : Prop := P 160 → False
def Clause145 (P : Nat → Prop) : Prop := P 161 → False
def Clause146 (P : Nat → Prop) : Prop := P 168 → False
def Clause147 (P : Nat → Prop) : Prop := P 169 → False
def Clause148 (P : Nat → Prop) : Prop := P 152 → False
def Clause149 (P : Nat → Prop) : Prop := P 153 → False
def Clause150 (P : Nat → Prop) : Prop := P 72 → False
def Clause151 (P : Nat → Prop) : Prop := P 73 → False
def Clause152 (P : Nat → Prop) : Prop := P 225 → False
def Clause153 (P : Nat → Prop) : Prop := P 226 → False
def Clause154 (P : Nat → Prop) : Prop := P 229 → False
def Clause155 (P : Nat → Prop) : Prop := P 265 → False
def Clause156 (P : Nat → Prop) : Prop := P 266 → False
def Clause157 (P : Nat → Prop) : Prop := P 269 → False
def Clause158 (P : Nat → Prop) : Prop := P 270 → False
def Clause159 (P : Nat → Prop) : Prop := P 245 → False
def Clause160 (P : Nat → Prop) : Prop := P 246 → False
def Clause161 (P : Nat → Prop) : Prop := P 249 → False
def Clause162 (P : Nat → Prop) : Prop := P 250 → False
def Clause163 (P : Nat → Prop) : Prop := P 51 → False
def Clause164 (P : Nat → Prop) : Prop := P 220 → False
def Clause165 (P : Nat → Prop) : Prop := P 60 → False
def Clause166 (P : Nat → Prop) : Prop := P 61 → False
def Clause167 (P : Nat → Prop) : Prop := P 205 → False
def Clause168 (P : Nat → Prop) : Prop := P 206 → False
def Clause169 (P : Nat → Prop) : Prop := P 239 → False
def Clause170 (P : Nat → Prop) : Prop := P 70 → False
def Clause171 (P : Nat → Prop) : Prop := P 213 → False
def Clause172 (P : Nat → Prop) : Prop := P 214 → False
def Clause173 (P : Nat → Prop) : Prop := P 230 → False
def Clause174 (P : Nat → Prop) : Prop := P 233 → False
def Clause175 (P : Nat → Prop) : Prop := P 234 → False
def Clause176 (P : Nat → Prop) : Prop := P 273 → False
def Clause177 (P : Nat → Prop) : Prop := P 274 → False
def Clause178 (P : Nat → Prop) : Prop := P 155 → False
def Clause179 (P : Nat → Prop) : Prop := P 84 → False
def Clause180 (P : Nat → Prop) : Prop := P 0 → P 5 → False
def Clause181 (P : Nat → Prop) : Prop := P 0 → P 10 → False
def Clause182 (P : Nat → Prop) : Prop := P 6 → P 11 → False
def Clause183 (P : Nat → Prop) : Prop := P 6 → P 12 → False
def Clause184 (P : Nat → Prop) : Prop := P 6 → P 13 → False
def Clause185 (P : Nat → Prop) : Prop := P 14 → P 39 → False
def Clause186 (P : Nat → Prop) : Prop := P 118 → P 191 → False
def Clause187 (P : Nat → Prop) : Prop := P 42 → P 192 → False
def Clause188 (P : Nat → Prop) : Prop := P 14 → P 43 → False
def Clause189 (P : Nat → Prop) : Prop := P 46 → P 191 → False
def Clause190 (P : Nat → Prop) : Prop := P 122 → P 192 → False
def Clause191 (P : Nat → Prop) : Prop := P 46 → P 193 → False
def Clause192 (P : Nat → Prop) : Prop := P 46 → P 194 → False
def Clause193 (P : Nat → Prop) : Prop := P 14 → P 47 → False
def Clause194 (P : Nat → Prop) : Prop := P 15 → P 20 → False
def Clause195 (P : Nat → Prop) : Prop := P 11 → P 21 → False
def Clause196 (P : Nat → Prop) : Prop := P 190 → P 275 → False
def Clause197 (P : Nat → Prop) : Prop := P 190 → P 276 → False
def Clause198 (P : Nat → Prop) : Prop := P 190 → P 280 → False
def Clause199 (P : Nat → Prop) : Prop := P 277 → P 282 → False
def Clause200 (P : Nat → Prop) : Prop := P 122 → P 277 → False
def Clause201 (P : Nat → Prop) : Prop := P 203 → P 277 → False
def Clause202 (P : Nat → Prop) : Prop := P 207 → P 277 → False
def Clause203 (P : Nat → Prop) : Prop := P 123 → P 208 → False
def Clause204 (P : Nat → Prop) : Prop := P 0 → P 209 → False
def Clause205 (P : Nat → Prop) : Prop := P 0 → P 210 → False
def Clause206 (P : Nat → Prop) : Prop := P 211 → P 283 → False
def Clause207 (P : Nat → Prop) : Prop := P 38 → P 277 → False
def Clause208 (P : Nat → Prop) : Prop := P 58 → P 98 → False
def Clause209 (P : Nat → Prop) : Prop := P 99 → P 277 → False
def Clause210 (P : Nat → Prop) : Prop := P 58 → P 102 → False
def Clause211 (P : Nat → Prop) : Prop := P 39 → P 103 → False
def Clause212 (P : Nat → Prop) : Prop := P 58 → P 106 → False
def Clause213 (P : Nat → Prop) : Prop := P 39 → P 107 → False
def Clause214 (P : Nat → Prop) : Prop := P 39 → P 59 → False
def Clause215 (P : Nat → Prop) : Prop := P 62 → P 98 → False
def Clause216 (P : Nat → Prop) : Prop := P 62 → P 102 → False
def Clause217 (P : Nat → Prop) : Prop := P 248 → P 283 → False
def Clause218 (P : Nat → Prop) : Prop := P 66 → P 251 → False
def Clause219 (P : Nat → Prop) : Prop := P 123 → P 252 → False
def Clause220 (P : Nat → Prop) : Prop := P 15 → P 253 → False
def Clause221 (P : Nat → Prop) : Prop := P 15 → P 254 → False
def Clause222 (P : Nat → Prop) : Prop := P 42 → P 277 → False
def Clause223 (P : Nat → Prop) : Prop := P 43 → P 123 → False
def Clause224 (P : Nat → Prop) : Prop := P 46 → P 277 → False
def Clause225 (P : Nat → Prop) : Prop := P 47 → P 83 → False
def Clause226 (P : Nat → Prop) : Prop := P 87 → P 123 → False
def Clause227 (P : Nat → Prop) : Prop := P 7 → P 88 → False
def Clause228 (P : Nat → Prop) : Prop := P 7 → P 89 → False
def Clause229 (P : Nat → Prop) : Prop := P 103 → P 277 → False
def Clause230 (P : Nat → Prop) : Prop := P 47 → P 63 → False
def Clause231 (P : Nat → Prop) : Prop := P 47 → P 67 → False
def Clause232 (P : Nat → Prop) : Prop := P 126 → P 283 → False
def Clause233 (P : Nat → Prop) : Prop := P 127 → P 208 → False
def Clause234 (P : Nat → Prop) : Prop := P 127 → P 212 → False
def Clause235 (P : Nat → Prop) : Prop := P 58 → P 284 → False
def Clause236 (P : Nat → Prop) : Prop := P 138 → P 284 → False
def Clause237 (P : Nat → Prop) : Prop := P 142 → P 284 → False
def Clause238 (P : Nat → Prop) : Prop := P 123 → P 143 → False
def Clause239 (P : Nat → Prop) : Prop := P 11 → P 144 → False
def Clause240 (P : Nat → Prop) : Prop := P 11 → P 145 → False
def Clause241 (P : Nat → Prop) : Prop := P 146 → P 284 → False
def Clause242 (P : Nat → Prop) : Prop := P 204 → P 224 → False
def Clause243 (P : Nat → Prop) : Prop := P 227 → P 284 → False
def Clause244 (P : Nat → Prop) : Prop := P 231 → P 284 → False
def Clause245 (P : Nat → Prop) : Prop := P 126 → P 284 → False
def Clause246 (P : Nat → Prop) : Prop := P 47 → P 127 → False
def Clause247 (P : Nat → Prop) : Prop := P 190 → P 281 → False
def Clause248 (P : Nat → Prop) : Prop := P 278 → P 283 → False
def Clause249 (P : Nat → Prop) : Prop := P 58 → P 279 → False
def Clause250 (P : Nat → Prop) : Prop := P 146 → P 279 → False
def Clause251 (P : Nat → Prop) : Prop := P 62 → P 279 → False
def Clause252 (P : Nat → Prop) : Prop := P 66 → P 279 → False
def Clause253 (P : Nat → Prop) : Prop := P 38 → P 279 → False
def Clause254 (P : Nat → Prop) : Prop := P 39 → P 63 → False
def Clause255 (P : Nat → Prop) : Prop := P 118 → P 283 → False
def Clause256 (P : Nat → Prop) : Prop := P 39 → P 119 → False
def Clause257 (P : Nat → Prop) : Prop := P 67 → P 147 → False
def Clause258 (P : Nat → Prop) : Prop := P 67 → P 127 → False
def Clause259 (P : Nat → Prop) : Prop := P 42 → P 279 → False
def Clause260 (P : Nat → Prop) : Prop := P 43 → P 127 → False
def Clause261 (P : Nat → Prop) : Prop := P 46 → P 279 → False
def Clause262 (P : Nat → Prop) : Prop := P 203 → P 279 → False
def Clause263 (P : Nat → Prop) : Prop := P 223 → P 279 → False
def Clause264 (P : Nat → Prop) : Prop := P 227 → P 279 → False
def Clause265 (P : Nat → Prop) : Prop := P 231 → P 279 → False
def Clause266 (P : Nat → Prop) : Prop := P 207 → P 279 → False
def Clause267 (P : Nat → Prop) : Prop := P 211 → P 279 → False
def Clause268 (P : Nat → Prop) : Prop := P 279 → P 284 → False
def Clause269 (P : Nat → Prop) : Prop := P 38 → P 191 → False
def Clause270 (P : Nat → Prop) : Prop := P 122 → P 191 → False
def Clause271 (P : Nat → Prop) : Prop := P 223 → P 243 → False
def Clause272 (P : Nat → Prop) : Prop := P 244 → P 264 → False
def Clause273 (P : Nat → Prop) : Prop := P 223 → P 251 → False
def Clause274 (P : Nat → Prop) : Prop := P 191 → P 281 → False
def Clause275 (P : Nat → Prop) : Prop := P 264 → P 282 → False
def Clause276 (P : Nat → Prop) : Prop := P 227 → P 271 → False
def Clause277 (P : Nat → Prop) : Prop := P 123 → P 228 → False
def Clause278 (P : Nat → Prop) : Prop := P 191 → P 276 → False
def Clause279 (P : Nat → Prop) : Prop := P 98 → P 263 → False
def Clause280 (P : Nat → Prop) : Prop := P 98 → P 267 → False
def Clause281 (P : Nat → Prop) : Prop := P 102 → P 267 → False
def Clause282 (P : Nat → Prop) : Prop := P 231 → P 271 → False
def Clause283 (P : Nat → Prop) : Prop := P 142 → P 231 → False
def Clause284 (P : Nat → Prop) : Prop := P 146 → P 231 → False
def Clause285 (P : Nat → Prop) : Prop := P 275 → P 280 → False
def Clause286 (P : Nat → Prop) : Prop := P 98 → P 271 → False
def Clause287 (P : Nat → Prop) : Prop := P 102 → P 271 → False
def Clause288 (P : Nat → Prop) : Prop := P 106 → P 271 → False
def Clause289 (P : Nat → Prop) : Prop := P 139 → P 224 → False
def Clause290 (P : Nat → Prop) : Prop := P 107 → P 119 → False
def Clause291 (P : Nat → Prop) : Prop := P 58 → P 158 → False
def Clause292 (P : Nat → Prop) : Prop := P 58 → P 162 → False
def Clause293 (P : Nat → Prop) : Prop := P 123 → P 163 → False
def Clause294 (P : Nat → Prop) : Prop := P 11 → P 164 → False
def Clause295 (P : Nat → Prop) : Prop := P 11 → P 165 → False
def Clause296 (P : Nat → Prop) : Prop := P 58 → P 166 → False
def Clause297 (P : Nat → Prop) : Prop := P 123 → P 167 → False
def Clause298 (P : Nat → Prop) : Prop := P 62 → P 162 → False
def Clause299 (P : Nat → Prop) : Prop := P 66 → P 271 → False
def Clause300 (P : Nat → Prop) : Prop := P 38 → P 192 → False
def Clause301 (P : Nat → Prop) : Prop := P 275 → P 281 → False
def Clause302 (P : Nat → Prop) : Prop := P 192 → P 282 → False
def Clause303 (P : Nat → Prop) : Prop := P 158 → P 243 → False
def Clause304 (P : Nat → Prop) : Prop := P 158 → P 247 → False
def Clause305 (P : Nat → Prop) : Prop := P 158 → P 251 → False
def Clause306 (P : Nat → Prop) : Prop := P 78 → P 162 → False
def Clause307 (P : Nat → Prop) : Prop := P 82 → P 162 → False
def Clause308 (P : Nat → Prop) : Prop := P 67 → P 83 → False
def Clause309 (P : Nat → Prop) : Prop := P 138 → P 162 → False
def Clause310 (P : Nat → Prop) : Prop := P 98 → P 178 → False
def Clause311 (P : Nat → Prop) : Prop := P 179 → P 264 → False
def Clause312 (P : Nat → Prop) : Prop := P 183 → P 283 → False
def Clause313 (P : Nat → Prop) : Prop := P 86 → P 106 → False
def Clause314 (P : Nat → Prop) : Prop := P 227 → P 251 → False
def Clause315 (P : Nat → Prop) : Prop := P 166 → P 251 → False
def Clause316 (P : Nat → Prop) : Prop := P 192 → P 276 → False
def Clause317 (P : Nat → Prop) : Prop := P 192 → P 277 → False
def Clause318 (P : Nat → Prop) : Prop := P 268 → P 283 → False
def Clause319 (P : Nat → Prop) : Prop := P 79 → P 99 → False
def Clause320 (P : Nat → Prop) : Prop := P 62 → P 106 → False
def Clause321 (P : Nat → Prop) : Prop := P 193 → P 282 → False
def Clause322 (P : Nat → Prop) : Prop := P 193 → P 283 → False
def Clause323 (P : Nat → Prop) : Prop := P 193 → P 284 → False
def Clause324 (P : Nat → Prop) : Prop := P 193 → P 277 → False
def Clause325 (P : Nat → Prop) : Prop := P 193 → P 278 → False
def Clause326 (P : Nat → Prop) : Prop := P 193 → P 279 → False
def Clause327 (P : Nat → Prop) : Prop := P 62 → P 194 → False
def Clause328 (P : Nat → Prop) : Prop := P 66 → P 194 → False
def Clause329 (P : Nat → Prop) : Prop := P 118 → P 194 → False
def Clause330 (P : Nat → Prop) : Prop := P 138 → P 194 → False
def Clause331 (P : Nat → Prop) : Prop := P 158 → P 263 → False
def Clause332 (P : Nat → Prop) : Prop := P 139 → P 159 → False
def Clause333 (P : Nat → Prop) : Prop := P 146 → P 194 → False
def Clause334 (P : Nat → Prop) : Prop := P 126 → P 194 → False
def Clause335 (P : Nat → Prop) : Prop := P 42 → P 194 → False
def Clause336 (P : Nat → Prop) : Prop := P 78 → P 263 → False
def Clause337 (P : Nat → Prop) : Prop := P 59 → P 79 → False
def Clause338 (P : Nat → Prop) : Prop := P 78 → P 267 → False
def Clause339 (P : Nat → Prop) : Prop := P 82 → P 267 → False
def Clause340 (P : Nat → Prop) : Prop := P 59 → P 276 → False
def Clause341 (P : Nat → Prop) : Prop := P 211 → P 277 → False
def Clause342 (P : Nat → Prop) : Prop := P 11 → P 26 → False
def Clause343 (P : Nat → Prop) : Prop := P 22 → P 27 → False
def Clause344 (P : Nat → Prop) : Prop := P 138 → P 243 → False
def Clause345 (P : Nat → Prop) : Prop := P 264 → P 281 → False
def Clause346 (P : Nat → Prop) : Prop := P 162 → P 182 → False
def Clause347 (P : Nat → Prop) : Prop := P 146 → P 166 → False
def Clause348 (P : Nat → Prop) : Prop := P 59 → P 119 → False
def Clause349 (P : Nat → Prop) : Prop := P 119 → P 272 → False
def Clause350 (P : Nat → Prop) : Prop := P 118 → P 282 → False
def Clause351 (P : Nat → Prop) : Prop := P 122 → P 282 → False
def Clause352 (P : Nat → Prop) : Prop := P 122 → P 283 → False
def Clause353 (P : Nat → Prop) : Prop := P 207 → P 283 → False
def Clause354 (P : Nat → Prop) : Prop := P 123 → P 248 → False
def Clause355 (P : Nat → Prop) : Prop := P 119 → P 252 → False
def Clause356 (P : Nat → Prop) : Prop := P 126 → P 191 → False
def Clause357 (P : Nat → Prop) : Prop := P 126 → P 192 → False
def Clause358 (P : Nat → Prop) : Prop := P 127 → P 252 → False
def Clause359 (P : Nat → Prop) : Prop := P 66 → P 284 → False
def Clause360 (P : Nat → Prop) : Prop := P 278 → P 284 → False
def Clause361 (P : Nat → Prop) : Prop := P 162 → P 247 → False
def Clause362 (P : Nat → Prop) : Prop := P 23 → P 39 → False
def Clause363 (P : Nat → Prop) : Prop := P 119 → P 268 → False
def Clause364 (P : Nat → Prop) : Prop := P 24 → P 39 → False
def Clause365 (P : Nat → Prop) : Prop := P 38 → P 276 → False
def Clause366 (P : Nat → Prop) : Prop := P 42 → P 276 → False
def Clause367 (P : Nat → Prop) : Prop := P 146 → P 186 → False
def Clause368 (P : Nat → Prop) : Prop := P 7 → P 16 → False
def Clause369 (P : Nat → Prop) : Prop := P 7 → P 17 → False
def Clause370 (P : Nat → Prop) : Prop := P 18 → P 22 → False
def Clause371 (P : Nat → Prop) : Prop := P 18 → P 23 → False
def Clause372 (P : Nat → Prop) : Prop := P 18 → P 24 → False
def Clause373 (P : Nat → Prop) : Prop := P 19 → P 282 → False
def Clause374 (P : Nat → Prop) : Prop := P 19 → P 283 → False
def Clause375 (P : Nat → Prop) : Prop := P 19 → P 284 → False
def Clause376 (P : Nat → Prop) : Prop := P 19 → P 276 → False
def Clause377 (P : Nat → Prop) : Prop := P 19 → P 277 → False
def Clause378 (P : Nat → Prop) : Prop := P 19 → P 278 → False
def Clause379 (P : Nat → Prop) : Prop := P 19 → P 279 → False
def Clause380 (P : Nat → Prop) : Prop := P 7 → P 12 → False
def Clause381 (P : Nat → Prop) : Prop := P 7 → P 13 → False
def Clause382 (P : Nat → Prop) : Prop := P 8 → P 11 → False
def Clause383 (P : Nat → Prop) : Prop := P 8 → P 12 → False
def Clause384 (P : Nat → Prop) : Prop := P 8 → P 13 → False
def Clause385 (P : Nat → Prop) : Prop := P 9 → P 282 → False
def Clause386 (P : Nat → Prop) : Prop := P 9 → P 283 → False
def Clause387 (P : Nat → Prop) : Prop := P 9 → P 284 → False
def Clause388 (P : Nat → Prop) : Prop := P 9 → P 276 → False
def Clause389 (P : Nat → Prop) : Prop := P 9 → P 277 → False
def Clause390 (P : Nat → Prop) : Prop := P 9 → P 278 → False
def Clause391 (P : Nat → Prop) : Prop := P 9 → P 279 → False
def Clause392 (P : Nat → Prop) : Prop := P 1 → P 5 → False
def Clause393 (P : Nat → Prop) : Prop := P 1 → P 7 → False
def Clause394 (P : Nat → Prop) : Prop := P 1 → P 8 → False
def Clause395 (P : Nat → Prop) : Prop := P 5 → P 10 → False
def Clause396 (P : Nat → Prop) : Prop := P 5 → P 15 → False
def Clause397 (P : Nat → Prop) : Prop := P 5 → P 16 → False
def Clause398 (P : Nat → Prop) : Prop := P 20 → P 25 → False
def Clause399 (P : Nat → Prop) : Prop := P 5 → P 209 → False
def Clause400 (P : Nat → Prop) : Prop := P 5 → P 210 → False
def Clause401 (P : Nat → Prop) : Prop := P 5 → P 253 → False
def Clause402 (P : Nat → Prop) : Prop := P 5 → P 254 → False
def Clause403 (P : Nat → Prop) : Prop := P 17 → P 88 → False
def Clause404 (P : Nat → Prop) : Prop := P 17 → P 89 → False
def Clause405 (P : Nat → Prop) : Prop := P 223 → P 284 → False
def Clause406 (P : Nat → Prop) : Prop := P 62 → P 284 → False
def Clause407 (P : Nat → Prop) : Prop := P 278 → P 282 → False
def Clause408 (P : Nat → Prop) : Prop := P 43 → P 119 → False
def Clause409 (P : Nat → Prop) : Prop := P 142 → P 227 → False
def Clause410 (P : Nat → Prop) : Prop := P 42 → P 191 → False
def Clause411 (P : Nat → Prop) : Prop := P 118 → P 192 → False
def Clause412 (P : Nat → Prop) : Prop := P 62 → P 166 → False
def Clause413 (P : Nat → Prop) : Prop := P 38 → P 194 → False
def Clause414 (P : Nat → Prop) : Prop := P 58 → P 194 → False
def Clause415 (P : Nat → Prop) : Prop := P 122 → P 194 → False
def Clause416 (P : Nat → Prop) : Prop := P 142 → P 194 → False
def Clause417 (P : Nat → Prop) : Prop := P 126 → P 279 → False
def Clause418 (P : Nat → Prop) : Prop := P 203 → P 283 → False
def Clause419 (P : Nat → Prop) : Prop := P 142 → P 247 → False
def Clause420 (P : Nat → Prop) : Prop := P 46 → P 192 → False
def Clause421 (P : Nat → Prop) : Prop := P 118 → P 277 → False
def Clause422 (P : Nat → Prop) : Prop := P 18 → P 27 → False
def Clause423 (P : Nat → Prop) : Prop := P 18 → P 28 → False
def Clause424 (P : Nat → Prop) : Prop := P 18 → P 29 → False
def Clause425 (P : Nat → Prop) : Prop := P 2 → P 12 → False
def Clause426 (P : Nat → Prop) : Prop := P 2 → P 13 → False
def Clause427 (P : Nat → Prop) : Prop := P 20 → P 26 → False
def Clause428 (P : Nat → Prop) : Prop := P 6 → P 10 → False
def Clause429 (P : Nat → Prop) : Prop := P 2 → P 7 → False
def Clause430 (P : Nat → Prop) : Prop := P 2 → P 8 → False
def Clause431 (P : Nat → Prop) : Prop := P 3 → P 12 → False
def Clause432 (P : Nat → Prop) : Prop := P 3 → P 13 → False
def Clause433 (P : Nat → Prop) : Prop := P 3 → P 7 → False
def Clause434 (P : Nat → Prop) : Prop := P 3 → P 8 → False
def Clause435 (P : Nat → Prop) : Prop := P 4 → P 21 → False
def Clause436 (P : Nat → Prop) : Prop := P 4 → P 22 → False
def Clause437 (P : Nat → Prop) : Prop := P 4 → P 23 → False
def Clause438 (P : Nat → Prop) : Prop := P 4 → P 24 → False
def Clause439 (P : Nat → Prop) : Prop := P 4 → P 16 → False
def Clause440 (P : Nat → Prop) : Prop := P 4 → P 17 → False
def Clause441 (P : Nat → Prop) : Prop := P 0 → P 277 → P 281 → False
def Clause442 (P : Nat → Prop) : Prop := P 204 → P 277 → P 283 → False
def Clause443 (P : Nat → Prop) : Prop := P 11 → P 66 → P 243 → False
def Clause444 (P : Nat → Prop) : Prop := P 11 → P 66 → P 247 → False
def Clause445 (P : Nat → Prop) : Prop := P 67 → P 190 → P 277 → False
def Clause446 (P : Nat → Prop) : Prop := P 59 → P 123 → P 212 → False
def Clause447 (P : Nat → Prop) : Prop := P 107 → P 123 → P 212 → False
def Clause448 (P : Nat → Prop) : Prop := P 0 → P 138 → P 279 → False
def Clause449 (P : Nat → Prop) : Prop := P 123 → P 191 → P 283 → False
def Clause450 (P : Nat → Prop) : Prop := P 15 → P 102 → P 263 → False
def Clause451 (P : Nat → Prop) : Prop := P 11 → P 106 → P 263 → False
def Clause452 (P : Nat → Prop) : Prop := P 39 → P 139 → P 264 → False
def Clause453 (P : Nat → Prop) : Prop := P 11 → P 106 → P 267 → False
def Clause454 (P : Nat → Prop) : Prop := P 39 → P 191 → P 278 → False
def Clause455 (P : Nat → Prop) : Prop := P 39 → P 123 → P 232 → False
def Clause456 (P : Nat → Prop) : Prop := P 123 → P 268 → P 280 → False
def Clause457 (P : Nat → Prop) : Prop := P 127 → P 191 → P 282 → False
def Clause458 (P : Nat → Prop) : Prop := P 127 → P 191 → P 283 → False
def Clause459 (P : Nat → Prop) : Prop := P 127 → P 191 → P 277 → False
def Clause460 (P : Nat → Prop) : Prop := P 47 → P 99 → P 275 → False
def Clause461 (P : Nat → Prop) : Prop := P 47 → P 191 → P 277 → False
def Clause462 (P : Nat → Prop) : Prop := P 47 → P 191 → P 278 → False
def Clause463 (P : Nat → Prop) : Prop := P 47 → P 59 → P 275 → False
def Clause464 (P : Nat → Prop) : Prop := P 0 → P 62 → P 158 → False
def Clause465 (P : Nat → Prop) : Prop := P 11 → P 66 → P 263 → False
def Clause466 (P : Nat → Prop) : Prop := P 11 → P 66 → P 267 → False
def Clause467 (P : Nat → Prop) : Prop := P 59 → P 123 → P 232 → False
def Clause468 (P : Nat → Prop) : Prop := P 123 → P 159 → P 275 → False
def Clause469 (P : Nat → Prop) : Prop := P 67 → P 79 → P 275 → False
def Clause470 (P : Nat → Prop) : Prop := P 67 → P 99 → P 275 → False
def Clause471 (P : Nat → Prop) : Prop := P 39 → P 192 → P 278 → False
def Clause472 (P : Nat → Prop) : Prop := P 212 → P 264 → P 275 → False
def Clause473 (P : Nat → Prop) : Prop := P 192 → P 272 → P 283 → False
def Clause474 (P : Nat → Prop) : Prop := P 99 → P 127 → P 275 → False
def Clause475 (P : Nat → Prop) : Prop := P 119 → P 192 → P 278 → False
def Clause476 (P : Nat → Prop) : Prop := P 47 → P 59 → P 280 → False
def Clause477 (P : Nat → Prop) : Prop := P 47 → P 159 → P 280 → False
def Clause478 (P : Nat → Prop) : Prop := P 47 → P 123 → P 272 → False
def Clause479 (P : Nat → Prop) : Prop := P 7 → P 193 → P 276 → False
def Clause480 (P : Nat → Prop) : Prop := P 22 → P 166 → P 263 → False
def Clause481 (P : Nat → Prop) : Prop := P 67 → P 123 → P 272 → False
def Clause482 (P : Nat → Prop) : Prop := P 11 → P 86 → P 263 → False
def Clause483 (P : Nat → Prop) : Prop := P 11 → P 86 → P 267 → False
def Clause484 (P : Nat → Prop) : Prop := P 67 → P 123 → P 268 → False
def Clause485 (P : Nat → Prop) : Prop := P 47 → P 123 → P 268 → False
def Clause486 (P : Nat → Prop) : Prop := P 15 → P 278 → P 281 → False
def Clause487 (P : Nat → Prop) : Prop := P 5 → P 278 → P 281 → False
def Clause488 (P : Nat → Prop) : Prop := P 5 → P 138 → P 279 → False
def Clause489 (P : Nat → Prop) : Prop := P 39 → P 142 → P 279 → False
def Clause490 (P : Nat → Prop) : Prop := P 17 → P 146 → P 227 → False
def Clause491 (P : Nat → Prop) : Prop := P 17 → P 102 → P 263 → False
def Clause492 (P : Nat → Prop) : Prop := P 5 → P 62 → P 158 → False
def Clause493 (P : Nat → Prop) : Prop := P 47 → P 103 → P 275 → False
def Clause494 (P : Nat → Prop) : Prop := P 17 → P 193 → P 276 → False
def Clause495 (P : Nat → Prop) : Prop := P 11 → P 194 → P 223 → False
def Clause496 (P : Nat → Prop) : Prop := P 5 → P 82 → P 263 → False
def Clause497 (P : Nat → Prop) : Prop := P 67 → P 138 → P 247 → False
def Clause498 (P : Nat → Prop) : Prop := P 39 → P 123 → P 264 → P 280 → False
def Clause499 (P : Nat → Prop) : Prop := P 123 → P 191 → P 272 → P 277 → False
def Clause500 (P : Nat → Prop) : Prop := P 39 → P 123 → P 244 → P 275 → False
def Clause501 (P : Nat → Prop) : Prop := P 39 → P 123 → P 190 → P 244 → False
def Clause502 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 25 → P 192 → P 39 → P 123 → P 204 → P 275 → P 283 → P 162 → P 67 → P 86 → P 146 → P 227 → P 243 → P 264 → P 98 → P 187 → False
def Clause503 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 25 → P 192 → P 39 → P 123 → P 204 → P 275 → P 283 → P 162 → P 67 → P 86 → P 146 → P 227 → P 243 → P 264 → P 102 → P 178 → False
def Clause504 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 25 → P 192 → P 39 → P 123 → P 204 → P 275 → P 283 → P 162 → P 67 → P 86 → P 146 → P 227 → P 243 → P 264 → P 102 → P 187 → False
def Clause505 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 28 → P 243 → P 39 → P 67 → P 123 → P 264 → P 146 → P 162 → P 283 → P 275 → P 86 → P 192 → P 204 → P 227 → P 98 → P 187 → False
def Clause506 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 28 → P 243 → P 39 → P 67 → P 123 → P 264 → P 146 → P 162 → P 283 → P 275 → P 86 → P 192 → P 204 → P 227 → P 102 → P 178 → False
def Clause507 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 28 → P 243 → P 39 → P 67 → P 123 → P 264 → P 146 → P 162 → P 283 → P 275 → P 86 → P 192 → P 204 → P 227 → P 102 → P 187 → False
def Clause508 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 29 → P 192 → P 39 → P 123 → P 204 → P 275 → P 243 → P 67 → P 86 → P 146 → P 162 → P 227 → P 264 → P 283 → P 98 → P 187 → False
def Clause509 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 29 → P 192 → P 39 → P 123 → P 204 → P 275 → P 243 → P 67 → P 86 → P 146 → P 162 → P 227 → P 264 → P 283 → P 102 → P 178 → False
def Clause510 (P : Nat → Prop) : Prop := P 0 → P 7 → P 11 → P 15 → P 22 → P 29 → P 192 → P 39 → P 123 → P 204 → P 275 → P 243 → P 67 → P 86 → P 146 → P 162 → P 227 → P 264 → P 283 → P 102 → P 187 → False
def Clause511 (P : Nat → Prop) : Prop := P 252 → ¬ P 119 → P 283 → ¬ P 126 → False
def Clause512 (P : Nat → Prop) : Prop := P 123 → P 272 → ¬ P 59 → ¬ P 38 → ¬ P 42 → ¬ P 46 → P 284 → False
def Clause513 (P : Nat → Prop) : Prop := P 127 → ¬ P 59 → ¬ P 38 → ¬ P 42 → ¬ P 46 → P 284 → False
def Clause514 (P : Nat → Prop) : Prop := P 47 → ¬ P 59 → P 284 → False
def Clause515 (P : Nat → Prop) : Prop := P 43 → ¬ P 127 → P 283 → ¬ P 126 → False
def Clause516 (P : Nat → Prop) : Prop := P 13 → ¬ P 7 → ¬ P 5 → ¬ P 9 → False
def Clause517 (P : Nat → Prop) : Prop := P 6 → ¬ P 13 → ¬ P 11 → ¬ P 14 → False
def Clause518 (P : Nat → Prop) : Prop := P 89 → ¬ P 11 → ¬ P 0 → P 254 → P 39 → P 284 → False
def Clause519 (P : Nat → Prop) : Prop := P 4 → ¬ P 15 → P 39 → ¬ P 19 → False
def Clause520 (P : Nat → Prop) : Prop := P 1 → ¬ P 6 → ¬ P 5 → ¬ P 9 → False
def Clause521 (P : Nat → Prop) : Prop := P 2 → ¬ P 6 → ¬ P 5 → ¬ P 9 → False
def Clause522 (P : Nat → Prop) : Prop := ¬ P 6 → ¬ P 0 → ¬ P 4 → ¬ P 5 → ¬ P 9 → False
def Clause523 (P : Nat → Prop) : Prop := ¬ P 13 → P 6 → ¬ P 14 → False
def Clause524 (P : Nat → Prop) : Prop := P 6 → ¬ P 14 → False
def Clause525 (P : Nat → Prop) : Prop := P 11 → ¬ P 139 → ¬ P 143 → ¬ P 147 → P 284 → False
def Clause526 (P : Nat → Prop) : Prop := P 12 → ¬ P 5 → ¬ P 6 → ¬ P 9 → False
def Clause527 (P : Nat → Prop) : Prop := P 254 → ¬ P 11 → P 39 → P 284 → False
def Clause528 (P : Nat → Prop) : Prop := P 13 → P 39 → P 284 → False
def Clause529 (P : Nat → Prop) : Prop := P 5 → ¬ P 13 → ¬ P 11 → P 39 → ¬ P 19 → False
def Clause530 (P : Nat → Prop) : Prop := P 281 → P 282 → P 283 → P 284 → False
def Clause531 (P : Nat → Prop) : Prop := P 39 → ¬ P 5 → ¬ P 13 → P 283 → P 284 → False
def Clause532 (P : Nat → Prop) : Prop := P 4 → ¬ P 19 → False
def Clause533 (P : Nat → Prop) : Prop := P 38 → ¬ P 191 → P 282 → P 284 → False
def Clause534 (P : Nat → Prop) : Prop := P 42 → ¬ P 191 → P 282 → P 284 → False
def Clause535 (P : Nat → Prop) : Prop := P 190 → ¬ P 277 → P 284 → False
def Clause536 (P : Nat → Prop) : Prop := P 191 → P 14 → ¬ P 39 → False
def Clause537 (P : Nat → Prop) : Prop := P 14 → ¬ P 39 → P 282 → P 284 → False
def Clause538 (P : Nat → Prop) : Prop := P 18 → P 11 → False
def Clause539 (P : Nat → Prop) : Prop := P 43 → P 283 → ¬ P 126 → False
def Clause540 (P : Nat → Prop) : Prop := P 38 → P 282 → P 284 → False
def Clause541 (P : Nat → Prop) : Prop := P 42 → P 282 → P 284 → False
def Clause542 (P : Nat → Prop) : Prop := P 46 → ¬ P 190 → ¬ P 192 → ¬ P 193 → False
def Clause543 (P : Nat → Prop) : Prop := P 47 → ¬ P 277 → P 284 → False
def Clause544 (P : Nat → Prop) : Prop := P 282 → P 283 → P 284 → False
def Clause545 (P : Nat → Prop) : Prop := P 39 → P 283 → P 284 → False
def Clause546 (P : Nat → Prop) : Prop := P 38 → ¬ P 191 → P 284 → False
def Clause547 (P : Nat → Prop) : Prop := P 42 → ¬ P 191 → P 284 → False
def Clause548 (P : Nat → Prop) : Prop := P 46 → P 284 → False
def Clause549 (P : Nat → Prop) : Prop := P 38 → P 284 → False
def Clause550 (P : Nat → Prop) : Prop := P 42 → P 284 → False
def Clause551 (P : Nat → Prop) : Prop := P 5 → ¬ P 212 → ¬ P 208 → ¬ P 204 → ¬ P 203 → ¬ P 207 → ¬ P 211 → False
def Clause552 (P : Nat → Prop) : Prop := P 283 → P 284 → False
def Clause553 (P : Nat → Prop) : Prop := P 59 → P 123 → P 277 → P 284 → False
def Clause554 (P : Nat → Prop) : Prop := P 123 → P 277 → P 284 → False
def Clause555 (P : Nat → Prop) : Prop := ¬ P 59 → P 277 → P 284 → False
def Clause556 (P : Nat → Prop) : Prop := P 277 → P 284 → False
def Clause557 (P : Nat → Prop) : Prop := P 118 → P 284 → False
def Clause558 (P : Nat → Prop) : Prop := P 119 → P 284 → False
def Clause559 (P : Nat → Prop) : Prop := P 122 → P 284 → False
def Clause560 (P : Nat → Prop) : Prop := P 127 → P 284 → False
def Clause561 (P : Nat → Prop) : Prop := P 284 → False
def Clause562 (P : Nat → Prop) : Prop := P 11 → ¬ P 139 → ¬ P 147 → ¬ P 142 → ¬ P 146 → ¬ P 138 → ¬ P 143 → False
def Clause563 (P : Nat → Prop) : Prop := P 13 → ¬ P 9 → ¬ P 5 → False
def Clause564 (P : Nat → Prop) : Prop := P 275 → ¬ P 282 → ¬ P 283 → False
def Clause565 (P : Nat → Prop) : Prop := P 267 → ¬ P 89 → ¬ P 88 → P 11 → ¬ P 83 → P 39 → ¬ P 87 → False
def Clause566 (P : Nat → Prop) : Prop := P 15 → ¬ P 86 → ¬ P 106 → P 263 → ¬ P 89 → ¬ P 88 → ¬ P 159 → ¬ P 165 → ¬ P 164 → ¬ P 21 → ¬ P 83 → P 39 → P 123 → False
def Clause567 (P : Nat → Prop) : Prop := P 227 → ¬ P 17 → ¬ P 16 → ¬ P 89 → ¬ P 88 → ¬ P 264 → ¬ P 159 → P 11 → ¬ P 277 → P 67 → P 39 → P 123 → False
def Clause568 (P : Nat → Prop) : Prop := ¬ P 9 → ¬ P 10 → ¬ P 5 → ¬ P 277 → P 194 → P 39 → P 123 → False
def Clause569 (P : Nat → Prop) : Prop := P 9 → ¬ P 277 → False
def Clause570 (P : Nat → Prop) : Prop := P 19 → ¬ P 277 → False
def Clause571 (P : Nat → Prop) : Prop := P 10 → ¬ P 277 → ¬ P 6 → False
def Clause572 (P : Nat → Prop) : Prop := P 263 → ¬ P 86 → ¬ P 106 → P 17 → P 5 → ¬ P 83 → P 39 → ¬ P 87 → False
def Clause573 (P : Nat → Prop) : Prop := P 271 → ¬ P 224 → ¬ P 223 → ¬ P 232 → ¬ P 228 → False
def Clause574 (P : Nat → Prop) : Prop := P 11 → ¬ P 264 → ¬ P 277 → P 194 → P 39 → P 123 → False
def Clause575 (P : Nat → Prop) : Prop := P 13 → ¬ P 1 → ¬ P 0 → ¬ P 4 → False
def Clause576 (P : Nat → Prop) : Prop := ¬ P 277 → P 194 → P 39 → P 123 → False
def Clause577 (P : Nat → Prop) : Prop := P 5 → ¬ P 271 → ¬ P 264 → P 11 → ¬ P 19 → ¬ P 272 → ¬ P 268 → ¬ P 83 → P 39 → ¬ P 87 → False
def Clause578 (P : Nat → Prop) : Prop := P 11 → P 194 → P 39 → P 123 → False
def Clause579 (P : Nat → Prop) : Prop := ¬ P 5 → ¬ P 11 → ¬ P 4 → ¬ P 9 → ¬ P 14 → False
def Clause580 (P : Nat → Prop) : Prop := P 194 → P 39 → P 123 → False
def Clause581 (P : Nat → Prop) : Prop := ¬ P 19 → P 5 → ¬ P 11 → P 39 → False
def Clause582 (P : Nat → Prop) : Prop := P 19 → False
def Clause583 (P : Nat → Prop) : Prop := P 4 → False
def Clause584 (P : Nat → Prop) : Prop := P 9 → False
def Clause585 (P : Nat → Prop) : Prop := ¬ P 11 → P 39 → False
def Clause586 (P : Nat → Prop) : Prop := P 263 → ¬ P 159 → P 7 → P 39 → P 123 → False
def Clause587 (P : Nat → Prop) : Prop := P 268 → P 190 → ¬ P 277 → P 39 → P 123 → False
def Clause588 (P : Nat → Prop) : Prop := P 278 → P 190 → False
def Clause589 (P : Nat → Prop) : Prop := P 263 → ¬ P 142 → ¬ P 138 → ¬ P 62 → ¬ P 146 → ¬ P 58 → P 7 → P 39 → P 123 → False
def Clause590 (P : Nat → Prop) : Prop := P 279 → P 0 → P 39 → P 123 → False
def Clause591 (P : Nat → Prop) : Prop := P 275 → ¬ P 247 → ¬ P 243 → ¬ P 162 → P 15 → P 39 → P 123 → False
def Clause592 (P : Nat → Prop) : Prop := P 278 → ¬ P 193 → ¬ P 191 → ¬ P 194 → P 39 → False
def Clause593 (P : Nat → Prop) : Prop := P 276 → ¬ P 193 → ¬ P 191 → ¬ P 194 → False
def Clause594 (P : Nat → Prop) : Prop := P 138 → P 67 → P 275 → P 15 → P 39 → P 123 → False
def Clause595 (P : Nat → Prop) : Prop := P 271 → ¬ P 99 → P 39 → False
def Clause596 (P : Nat → Prop) : Prop := P 142 → ¬ P 224 → ¬ P 244 → P 15 → ¬ P 232 → P 123 → False
def Clause597 (P : Nat → Prop) : Prop := P 251 → ¬ P 231 → ¬ P 224 → ¬ P 232 → ¬ P 228 → False
def Clause598 (P : Nat → Prop) : Prop := P 98 → P 243 → P 146 → P 67 → P 192 → P 275 → ¬ P 5 → P 39 → P 123 → False
def Clause599 (P : Nat → Prop) : Prop := P 25 → P 15 → P 275 → P 204 → P 227 → P 146 → P 243 → P 39 → P 123 → False
def Clause600 (P : Nat → Prop) : Prop := P 28 → P 15 → P 275 → P 204 → P 227 → P 146 → P 243 → P 39 → P 123 → False
def Clause601 (P : Nat → Prop) : Prop := P 15 → P 275 → P 204 → P 227 → P 146 → P 243 → P 39 → P 123 → False
def Clause602 (P : Nat → Prop) : Prop := P 16 → P 39 → False
def Clause603 (P : Nat → Prop) : Prop := P 283 → ¬ P 275 → P 204 → ¬ P 279 → ¬ P 194 → P 123 → False
def Clause604 (P : Nat → Prop) : Prop := ¬ P 193 → ¬ P 191 → P 67 → ¬ P 275 → ¬ P 279 → ¬ P 194 → P 39 → False
def Clause605 (P : Nat → Prop) : Prop := P 193 → ¬ P 275 → ¬ P 279 → P 7 → False
def Clause606 (P : Nat → Prop) : Prop := P 67 → ¬ P 283 → ¬ P 275 → ¬ P 271 → P 15 → P 39 → P 123 → False
def Clause607 (P : Nat → Prop) : Prop := P 98 → ¬ P 67 → ¬ P 66 → P 39 → False
def Clause608 (P : Nat → Prop) : Prop := P 106 → ¬ P 67 → ¬ P 66 → P 39 → False
def Clause609 (P : Nat → Prop) : Prop := P 102 → ¬ P 67 → ¬ P 66 → P 39 → False
def Clause610 (P : Nat → Prop) : Prop := P 191 → ¬ P 277 → ¬ P 275 → ¬ P 279 → P 39 → False
def Clause611 (P : Nat → Prop) : Prop := ¬ P 277 → ¬ P 193 → ¬ P 275 → ¬ P 279 → ¬ P 194 → P 39 → False
def Clause612 (P : Nat → Prop) : Prop := ¬ P 67 → ¬ P 99 → ¬ P 66 → P 39 → False
def Clause613 (P : Nat → Prop) : Prop := ¬ P 275 → ¬ P 66 → P 15 → P 39 → P 123 → False
def Clause614 (P : Nat → Prop) : Prop := P 277 → P 191 → P 275 → ¬ P 119 → False
def Clause615 (P : Nat → Prop) : Prop := P 67 → ¬ P 264 → ¬ P 159 → P 123 → ¬ P 271 → P 39 → False
def Clause616 (P : Nat → Prop) : Prop := P 15 → ¬ P 247 → ¬ P 243 → ¬ P 251 → ¬ P 244 → ¬ P 248 → ¬ P 252 → False
def Clause617 (P : Nat → Prop) : Prop := P 123 → P 191 → ¬ P 99 → P 275 → P 39 → False
def Clause618 (P : Nat → Prop) : Prop := P 191 → ¬ P 99 → P 275 → P 39 → False
def Clause619 (P : Nat → Prop) : Prop := P 283 → ¬ P 123 → P 275 → P 39 → False
def Clause620 (P : Nat → Prop) : Prop := ¬ P 99 → ¬ P 123 → P 275 → P 39 → False
def Clause621 (P : Nat → Prop) : Prop := ¬ P 123 → P 275 → P 39 → False
def Clause622 (P : Nat → Prop) : Prop := P 126 → ¬ P 191 → ¬ P 194 → P 275 → False
def Clause623 (P : Nat → Prop) : Prop := P 193 → P 275 → False
def Clause624 (P : Nat → Prop) : Prop := P 162 → ¬ P 66 → ¬ P 67 → P 39 → False
def Clause625 (P : Nat → Prop) : Prop := P 58 → ¬ P 162 → ¬ P 159 → ¬ P 167 → ¬ P 163 → P 11 → False
def Clause626 (P : Nat → Prop) : Prop := ¬ P 66 → ¬ P 67 → P 275 → P 39 → False
def Clause627 (P : Nat → Prop) : Prop := P 66 → P 275 → P 39 → False
def Clause628 (P : Nat → Prop) : Prop := P 251 → ¬ P 224 → ¬ P 139 → ¬ P 147 → ¬ P 159 → ¬ P 232 → ¬ P 167 → ¬ P 163 → ¬ P 228 → ¬ P 143 → P 11 → False
def Clause629 (P : Nat → Prop) : Prop := P 247 → ¬ P 139 → P 67 → ¬ P 159 → ¬ P 167 → ¬ P 163 → ¬ P 143 → P 11 → False
def Clause630 (P : Nat → Prop) : Prop := P 142 → ¬ P 223 → ¬ P 224 → ¬ P 232 → ¬ P 228 → False
def Clause631 (P : Nat → Prop) : Prop := P 5 → P 275 → P 39 → False
def Clause632 (P : Nat → Prop) : Prop := P 275 → P 39 → False
def Clause633 (P : Nat → Prop) : Prop := P 15 → P 146 → ¬ P 66 → P 39 → False
def Clause634 (P : Nat → Prop) : Prop := ¬ P 193 → P 67 → ¬ P 123 → P 146 → P 39 → False
def Clause635 (P : Nat → Prop) : Prop := P 193 → P 17 → ¬ P 279 → ¬ P 275 → False
def Clause636 (P : Nat → Prop) : Prop := P 146 → ¬ P 66 → P 39 → False
def Clause637 (P : Nat → Prop) : Prop := P 277 → ¬ P 193 → P 67 → P 5 → P 123 → P 39 → False
def Clause638 (P : Nat → Prop) : Prop := P 279 → ¬ P 147 → P 123 → P 243 → P 39 → False
def Clause639 (P : Nat → Prop) : Prop := P 67 → P 123 → P 243 → P 39 → False
def Clause640 (P : Nat → Prop) : Prop := P 279 → ¬ P 67 → ¬ P 66 → P 39 → False
def Clause641 (P : Nat → Prop) : Prop := P 123 → P 243 → P 39 → False
def Clause642 (P : Nat → Prop) : Prop := P 194 → ¬ P 67 → ¬ P 66 → P 39 → False
def Clause643 (P : Nat → Prop) : Prop := ¬ P 67 → ¬ P 66 → P 39 → False
def Clause644 (P : Nat → Prop) : Prop := P 193 → P 39 → False
def Clause645 (P : Nat → Prop) : Prop := P 194 → ¬ P 127 → ¬ P 123 → ¬ P 119 → False
def Clause646 (P : Nat → Prop) : Prop := ¬ P 279 → P 243 → P 39 → False
def Clause647 (P : Nat → Prop) : Prop := P 277 → ¬ P 126 → ¬ P 127 → ¬ P 123 → ¬ P 119 → False
def Clause648 (P : Nat → Prop) : Prop := P 118 → ¬ P 194 → ¬ P 193 → False
def Clause649 (P : Nat → Prop) : Prop := P 243 → P 39 → False
def Clause650 (P : Nat → Prop) : Prop := ¬ P 127 → ¬ P 126 → ¬ P 123 → P 39 → False
def Clause651 (P : Nat → Prop) : Prop := P 127 → P 39 → False
def Clause652 (P : Nat → Prop) : Prop := ¬ P 123 → P 39 → False
def Clause653 (P : Nat → Prop) : Prop := P 126 → P 39 → False
def Clause654 (P : Nat → Prop) : Prop := P 279 → P 39 → False
def Clause655 (P : Nat → Prop) : Prop := ¬ P 191 → P 39 → False
def Clause656 (P : Nat → Prop) : Prop := P 66 → P 39 → False
def Clause657 (P : Nat → Prop) : Prop := P 39 → False
def Clause658 (P : Nat → Prop) : Prop := P 191 → ¬ P 43 → ¬ P 47 → False
def Clause659 (P : Nat → Prop) : Prop := P 38 → ¬ P 191 → ¬ P 275 → ¬ P 279 → ¬ P 194 → ¬ P 193 → False
def Clause660 (P : Nat → Prop) : Prop := P 42 → ¬ P 191 → ¬ P 275 → ¬ P 279 → ¬ P 194 → ¬ P 193 → False
def Clause661 (P : Nat → Prop) : Prop := ¬ P 43 → ¬ P 275 → ¬ P 279 → ¬ P 194 → ¬ P 193 → ¬ P 47 → False
def Clause662 (P : Nat → Prop) : Prop := P 46 → ¬ P 276 → ¬ P 275 → ¬ P 279 → ¬ P 193 → False
def Clause663 (P : Nat → Prop) : Prop := P 190 → ¬ P 276 → ¬ P 275 → ¬ P 279 → P 67 → False
def Clause664 (P : Nat → Prop) : Prop := P 192 → P 43 → ¬ P 118 → ¬ P 127 → False
def Clause665 (P : Nat → Prop) : Prop := ¬ P 191 → ¬ P 275 → ¬ P 279 → ¬ P 194 → ¬ P 193 → P 67 → False
def Clause666 (P : Nat → Prop) : Prop := ¬ P 275 → ¬ P 279 → ¬ P 194 → ¬ P 193 → P 67 → False
def Clause667 (P : Nat → Prop) : Prop := P 191 → ¬ P 118 → P 67 → False
def Clause668 (P : Nat → Prop) : Prop := P 192 → ¬ P 118 → P 67 → False
def Clause669 (P : Nat → Prop) : Prop := ¬ P 194 → ¬ P 193 → P 67 → False
def Clause670 (P : Nat → Prop) : Prop := P 194 → P 67 → False
def Clause671 (P : Nat → Prop) : Prop := P 11 → P 193 → False
def Clause672 (P : Nat → Prop) : Prop := P 67 → False
def Clause673 (P : Nat → Prop) : Prop := P 12 → P 5 → False
def Clause674 (P : Nat → Prop) : Prop := P 14 → P 193 → False
def Clause675 (P : Nat → Prop) : Prop := P 193 → False
def Clause676 (P : Nat → Prop) : Prop := ¬ P 14 → ¬ P 11 → False
def Clause677 (P : Nat → Prop) : Prop := P 38 → ¬ P 191 → False
def Clause678 (P : Nat → Prop) : Prop := P 42 → ¬ P 191 → False
def Clause679 (P : Nat → Prop) : Prop := P 14 → False
def Clause680 (P : Nat → Prop) : Prop := P 6 → False
def Clause681 (P : Nat → Prop) : Prop := ¬ P 11 → False
def Clause682 (P : Nat → Prop) : Prop := P 21 → False
def Clause683 (P : Nat → Prop) : Prop := P 144 → False
def Clause684 (P : Nat → Prop) : Prop := P 145 → False
def Clause685 (P : Nat → Prop) : Prop := P 164 → False
def Clause686 (P : Nat → Prop) : Prop := P 165 → False
def Clause687 (P : Nat → Prop) : Prop := P 26 → False
def Clause688 (P : Nat → Prop) : Prop := P 8 → False
def Clause689 (P : Nat → Prop) : Prop := P 18 → False
def Clause690 (P : Nat → Prop) : Prop := ¬ P 43 → ¬ P 47 → False
def Clause691 (P : Nat → Prop) : Prop := P 46 → P 43 → False
def Clause692 (P : Nat → Prop) : Prop := P 277 → P 190 → P 43 → False
def Clause693 (P : Nat → Prop) : Prop := ¬ P 191 → P 43 → False
def Clause694 (P : Nat → Prop) : Prop := P 43 → False
def Clause695 (P : Nat → Prop) : Prop := ¬ P 47 → False
def Clause696 (P : Nat → Prop) : Prop := P 83 → False
def Clause697 (P : Nat → Prop) : Prop := P 63 → False
def Clause698 (P : Nat → Prop) : Prop := P 127 → False
def Clause699 (P : Nat → Prop) : Prop := ¬ P 204 → ¬ P 211 → ¬ P 208 → ¬ P 212 → ¬ P 203 → ¬ P 207 → False
def Clause700 (P : Nat → Prop) : Prop := P 279 → P 191 → ¬ P 118 → False
def Clause701 (P : Nat → Prop) : Prop := P 58 → ¬ P 159 → ¬ P 167 → ¬ P 163 → False
def Clause702 (P : Nat → Prop) : Prop := P 158 → P 62 → False
def Clause703 (P : Nat → Prop) : Prop := P 62 → ¬ P 159 → ¬ P 167 → ¬ P 163 → False
def Clause704 (P : Nat → Prop) : Prop := P 123 → ¬ P 264 → P 275 → False
def Clause705 (P : Nat → Prop) : Prop := P 66 → ¬ P 268 → ¬ P 272 → ¬ P 264 → False
def Clause706 (P : Nat → Prop) : Prop := P 58 → ¬ P 107 → P 275 → False
def Clause707 (P : Nat → Prop) : Prop := ¬ P 264 → P 191 → ¬ P 118 → False
def Clause708 (P : Nat → Prop) : Prop := P 62 → ¬ P 107 → ¬ P 99 → ¬ P 103 → False
def Clause709 (P : Nat → Prop) : Prop := P 7 → ¬ P 15 → False
def Clause710 (P : Nat → Prop) : Prop := ¬ P 251 → ¬ P 252 → ¬ P 247 → ¬ P 243 → ¬ P 244 → ¬ P 248 → False
def Clause711 (P : Nat → Prop) : Prop := P 191 → ¬ P 118 → False
def Clause712 (P : Nat → Prop) : Prop := P 119 → P 66 → ¬ P 264 → False
def Clause713 (P : Nat → Prop) : Prop := P 275 → P 268 → ¬ P 119 → ¬ P 194 → False
def Clause714 (P : Nat → Prop) : Prop := P 282 → ¬ P 275 → ¬ P 279 → ¬ P 276 → False
def Clause715 (P : Nat → Prop) : Prop := P 192 → ¬ P 123 → ¬ P 119 → ¬ P 118 → False
def Clause716 (P : Nat → Prop) : Prop := P 268 → ¬ P 119 → ¬ P 279 → ¬ P 194 → False
def Clause717 (P : Nat → Prop) : Prop := P 66 → ¬ P 264 → ¬ P 194 → False
def Clause718 (P : Nat → Prop) : Prop := P 283 → ¬ P 123 → ¬ P 119 → ¬ P 118 → False
def Clause719 (P : Nat → Prop) : Prop := ¬ P 123 → ¬ P 119 → ¬ P 194 → False
def Clause720 (P : Nat → Prop) : Prop := P 279 → P 123 → ¬ P 66 → False
def Clause721 (P : Nat → Prop) : Prop := P 278 → P 281 → False
def Clause722 (P : Nat → Prop) : Prop := P 281 → ¬ P 279 → ¬ P 275 → ¬ P 194 → False
def Clause723 (P : Nat → Prop) : Prop := P 59 → ¬ P 279 → ¬ P 275 → P 123 → ¬ P 194 → False
def Clause724 (P : Nat → Prop) : Prop := P 58 → ¬ P 279 → ¬ P 275 → P 123 → ¬ P 194 → False
def Clause725 (P : Nat → Prop) : Prop := P 123 → ¬ P 264 → ¬ P 194 → False
def Clause726 (P : Nat → Prop) : Prop := P 277 → ¬ P 59 → ¬ P 107 → ¬ P 66 → False
def Clause727 (P : Nat → Prop) : Prop := P 278 → P 119 → ¬ P 194 → False
def Clause728 (P : Nat → Prop) : Prop := P 279 → ¬ P 59 → ¬ P 66 → False
def Clause729 (P : Nat → Prop) : Prop := ¬ P 264 → ¬ P 194 → False
def Clause730 (P : Nat → Prop) : Prop := P 248 → ¬ P 194 → False
def Clause731 (P : Nat → Prop) : Prop := P 279 → ¬ P 66 → ¬ P 194 → False
def Clause732 (P : Nat → Prop) : Prop := P 119 → ¬ P 275 → ¬ P 66 → ¬ P 194 → False
def Clause733 (P : Nat → Prop) : Prop := ¬ P 275 → ¬ P 66 → ¬ P 194 → False
def Clause734 (P : Nat → Prop) : Prop := P 123 → P 275 → ¬ P 66 → False
def Clause735 (P : Nat → Prop) : Prop := ¬ P 66 → ¬ P 194 → False
def Clause736 (P : Nat → Prop) : Prop := P 252 → ¬ P 194 → False
def Clause737 (P : Nat → Prop) : Prop := ¬ P 194 → False
def Clause738 (P : Nat → Prop) : Prop := P 46 → False
def Clause739 (P : Nat → Prop) : Prop := P 62 → False
def Clause740 (P : Nat → Prop) : Prop := P 66 → False
def Clause741 (P : Nat → Prop) : Prop := P 118 → False
def Clause742 (P : Nat → Prop) : Prop := P 138 → False
def Clause743 (P : Nat → Prop) : Prop := P 146 → False
def Clause744 (P : Nat → Prop) : Prop := P 126 → False
def Clause745 (P : Nat → Prop) : Prop := P 42 → False
def Clause746 (P : Nat → Prop) : Prop := P 38 → False
def Clause747 (P : Nat → Prop) : Prop := P 58 → False
def Clause748 (P : Nat → Prop) : Prop := P 122 → False
def Clause749 (P : Nat → Prop) : Prop := P 142 → False
def Clause750 (P : Nat → Prop) : Prop := P 223 → False
def Clause751 (P : Nat → Prop) : Prop := P 191 → False
def Clause752 (P : Nat → Prop) : Prop := ¬ P 59 → False
def Clause753 (P : Nat → Prop) : Prop := P 79 → False
def Clause754 (P : Nat → Prop) : Prop := P 276 → False
def Clause755 (P : Nat → Prop) : Prop := P 119 → False
def Clause756 (P : Nat → Prop) : Prop := P 275 → False
def Clause757 (P : Nat → Prop) : Prop := P 280 → False
def Clause758 (P : Nat → Prop) : Prop := ¬ P 123 → False
def Clause759 (P : Nat → Prop) : Prop := P 208 → False
def Clause760 (P : Nat → Prop) : Prop := P 252 → False
def Clause761 (P : Nat → Prop) : Prop := P 87 → False
def Clause762 (P : Nat → Prop) : Prop := P 143 → False
def Clause763 (P : Nat → Prop) : Prop := P 228 → False
def Clause764 (P : Nat → Prop) : Prop := P 163 → False
def Clause765 (P : Nat → Prop) : Prop := P 167 → False
def Clause766 (P : Nat → Prop) : Prop := P 248 → False
def Clause767 (P : Nat → Prop) : Prop := P 268 → False
def Clause768 (P : Nat → Prop) : Prop := P 272 → False
def Clause769 (P : Nat → Prop) : Prop := P 279 → False
def Clause770 (P : Nat → Prop) : Prop := P 212 → False
def Clause771 (P : Nat → Prop) : Prop := P 232 → False
def Clause772 (P : Nat → Prop) : Prop := P 282 → False
def Clause773 (P : Nat → Prop) : Prop := P 98 → P 277 → False
def Clause774 (P : Nat → Prop) : Prop := P 106 → P 277 → False
def Clause775 (P : Nat → Prop) : Prop := P 277 → ¬ P 103 → ¬ P 99 → ¬ P 107 → False
def Clause776 (P : Nat → Prop) : Prop := P 278 → False
def Clause777 (P : Nat → Prop) : Prop := ¬ P 277 → False
def Clause778 (P : Nat → Prop) : Prop := P 203 → False
def Clause779 (P : Nat → Prop) : Prop := P 207 → False
def Clause780 (P : Nat → Prop) : Prop := P 99 → False
def Clause781 (P : Nat → Prop) : Prop := P 103 → False
def Clause782 (P : Nat → Prop) : Prop := P 192 → False
def Clause783 (P : Nat → Prop) : Prop := P 211 → False
def Clause784 (P : Nat → Prop) : Prop := P 98 → False
def Clause785 (P : Nat → Prop) : Prop := P 106 → False
def Clause786 (P : Nat → Prop) : Prop := ¬ P 107 → False
def Clause787 (P : Nat → Prop) : Prop := ¬ P 204 → False
def Clause788 (P : Nat → Prop) : Prop := P 224 → False
def Clause789 (P : Nat → Prop) : Prop := P 283 → False
def Clause790 (P : Nat → Prop) : Prop := P 271 → False
def Clause791 (P : Nat → Prop) : Prop := ¬ P 281 → False
def Clause792 (P : Nat → Prop) : Prop := P 190 → False
def Clause793 (P : Nat → Prop) : Prop := P 264 → False
def Clause794 (P : Nat → Prop) : Prop := P 0 → False
def Clause795 (P : Nat → Prop) : Prop := ¬ P 5 → False
def Clause796 (P : Nat → Prop) : Prop := P 1 → False
def Clause797 (P : Nat → Prop) : Prop := P 10 → False
def Clause798 (P : Nat → Prop) : Prop := P 15 → False
def Clause799 (P : Nat → Prop) : Prop := P 16 → False
def Clause800 (P : Nat → Prop) : Prop := P 209 → False
def Clause801 (P : Nat → Prop) : Prop := P 210 → False
def Clause802 (P : Nat → Prop) : Prop := P 253 → False
def Clause803 (P : Nat → Prop) : Prop := P 254 → False
def Clause804 (P : Nat → Prop) : Prop := P 12 → False
def Clause805 (P : Nat → Prop) : Prop := P 13 → False
def Clause806 (P : Nat → Prop) : Prop := P 7 → False
def Clause807 (P : Nat → Prop) : Prop := ¬ P 17 → False
def Clause808 (P : Nat → Prop) : Prop := P 88 → False
def Clause809 (P : Nat → Prop) : Prop := P 89 → False
def Clause810 (P : Nat → Prop) : Prop := P 102 → False
def Clause811 (P : Nat → Prop) : Prop := P 263 → False
def Clause812 (P : Nat → Prop) : Prop := ¬ P 267 → False
def Clause813 (P : Nat → Prop) : Prop := P 78 → False
def Clause814 (P : Nat → Prop) : Prop := P 82 → False
def Clause815 (P : Nat → Prop) : Prop := P 86 → False
def Clause816 (P : Nat → Prop) : Prop := False

private theorem rup511 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl219 : Clause219 P)
    (cl358 : Clause358 P)
    (cl11 : Clause11 P) : Clause511 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 122 := fun opp => cl352 opp arg2
  have u15 : ¬ P 118 := fun opp => cl255 opp arg2
  have u16 : ¬ P 123 := fun opp => cl219 opp arg0
  have u17 : ¬ P 127 := fun opp => cl358 opp arg0
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u15 arg1 u5 u4 u14 u16 u3 u2 arg3 u17 u1 u0

private theorem rup512 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl406 : Clause406 P)
    (cl359 : Clause359 P)
    (cl235 : Clause235 P)
    (cl223 : Clause223 P)
    (cl478 : Clause478 P)
    (cl481 : Clause481 P)
    (cl7 : Clause7 P)
    (cl8 : Clause8 P)
    (cl254 : Clause254 P) : Clause512 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 62 := fun opp => cl406 opp arg6
  have u29 : ¬ P 66 := fun opp => cl359 opp arg6
  have u30 : ¬ P 58 := fun opp => cl235 opp arg6
  have u31 : ¬ P 43 := fun opp => cl223 opp arg0
  have u32 : ¬ P 47 := fun opp => cl478 opp arg0 arg1
  have u33 : ¬ P 67 := fun opp => cl481 opp arg0 arg1
  have u34 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 arg3 opp u5 u4 arg4 u31 u3 u2 arg5 u32 u1 u0
  have u35 : P 63 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u30 arg2 u19 u18 u28 opp u17 u16 u29 u33 u15 u14
  exact cl254 u34 u35

private theorem rup513 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl406 : Clause406 P)
    (cl359 : Clause359 P)
    (cl235 : Clause235 P)
    (cl246 : Clause246 P)
    (cl258 : Clause258 P)
    (cl260 : Clause260 P)
    (cl7 : Clause7 P)
    (cl8 : Clause8 P)
    (cl254 : Clause254 P) : Clause513 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 62 := fun opp => cl406 opp arg5
  have u29 : ¬ P 66 := fun opp => cl359 opp arg5
  have u30 : ¬ P 58 := fun opp => cl235 opp arg5
  have u31 : ¬ P 47 := fun opp => cl246 opp arg0
  have u32 : ¬ P 67 := fun opp => cl258 opp arg0
  have u33 : ¬ P 43 := fun opp => cl260 opp arg0
  have u34 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 arg2 opp u5 u4 arg3 u33 u3 u2 arg4 u31 u1 u0
  have u35 : P 63 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u30 arg1 u19 u18 u28 opp u17 u16 u29 u32 u15 u14
  exact cl254 u34 u35

private theorem rup514 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl406 : Clause406 P)
    (cl359 : Clause359 P)
    (cl235 : Clause235 P)
    (cl230 : Clause230 P)
    (cl231 : Clause231 P)
    (cl8 : Clause8 P) : Clause514 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 62 := fun opp => cl406 opp arg2
  have u15 : ¬ P 66 := fun opp => cl359 opp arg2
  have u16 : ¬ P 58 := fun opp => cl235 opp arg2
  have u17 : ¬ P 63 := fun opp => cl230 arg0 opp
  have u18 : ¬ P 67 := fun opp => cl231 arg0 opp
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 arg1 u5 u4 u14 u17 u3 u2 u15 u18 u1 u0

private theorem rup515 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl11 : Clause11 P) : Clause515 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 122 := fun opp => cl352 opp arg2
  have u15 : ¬ P 118 := fun opp => cl255 opp arg2
  have u16 : ¬ P 123 := fun opp => cl223 arg0 opp
  have u17 : ¬ P 119 := fun opp => cl408 arg0 opp
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u15 u17 u5 u4 u14 u16 u3 u2 arg3 arg1 u1 u0

private theorem rup516 (P : Nat → Prop)
    (cl184 : Clause184 P)
    (cl384 : Clause384 P)
    (cl2 : Clause2 P) : Clause516 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 6 := fun opp => cl184 opp arg0
  have u1 : ¬ P 8 := fun opp => cl384 opp arg0
  exact cl2 arg2 u0 arg1 u1 arg3

private theorem rup517 (P : Nat → Prop)
    (cl183 : Clause183 P)
    (cl428 : Clause428 P)
    (cl3 : Clause3 P) : Clause517 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 12 := fun opp => cl183 arg0 opp
  have u1 : ¬ P 10 := fun opp => cl428 arg0 opp
  exact cl3 u1 arg2 u0 arg1 arg3

private theorem rup518 (P : Nat → Prop)
    (cl402 : Clause402 P)
    (cl221 : Clause221 P)
    (cl364 : Clause364 P)
    (cl362 : Clause362 P)
    (cl185 : Clause185 P)
    (cl387 : Clause387 P)
    (cl375 : Clause375 P)
    (cl228 : Clause228 P)
    (cl404 : Clause404 P)
    (cl516 : Clause516 P)
    (cl517 : Clause517 P)
    (cl2 : Clause2 P)
    (cl394 : Clause394 P)
    (cl430 : Clause430 P)
    (cl434 : Clause434 P)
    (cl1 : Clause1 P)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl439 : Clause439 P)
    (cl5 : Clause5 P)
    (cl4 : Clause4 P)
    (cl398 : Clause398 P)
    (cl427 : Clause427 P)
    (cl422 : Clause422 P)
    (cl423 : Clause423 P)
    (cl424 : Clause424 P)
    (cl6 : Clause6 P) : Clause518 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 5 := fun opp => cl402 opp arg3
  have u1 : ¬ P 15 := fun opp => cl221 opp arg3
  have u2 : ¬ P 24 := fun opp => cl364 opp arg4
  have u3 : ¬ P 23 := fun opp => cl362 opp arg4
  have u4 : ¬ P 14 := fun opp => cl185 opp arg4
  have u5 : ¬ P 9 := fun opp => cl387 opp arg5
  have u6 : ¬ P 19 := fun opp => cl375 opp arg5
  have u7 : ¬ P 7 := fun opp => cl228 opp arg0
  have u8 : ¬ P 17 := fun opp => cl404 opp arg0
  have u9 : ¬ P 13 := fun opp => cl516 opp u7 u0 u5
  have u10 : ¬ P 6 := fun opp => cl517 opp u9 arg1 u4
  have u11 : P 8 := Classical.byContradiction fun opp => cl2 u0 u10 u7 opp u5
  have u12 : ¬ P 1 := fun opp => cl394 opp u11
  have u13 : ¬ P 2 := fun opp => cl430 opp u11
  have u14 : ¬ P 3 := fun opp => cl434 opp u11
  have u15 : P 4 := Classical.byContradiction fun opp => cl1 arg2 u12 u13 u14 opp
  have u16 : ¬ P 21 := fun opp => cl435 u15 opp
  have u17 : ¬ P 22 := fun opp => cl436 u15 opp
  have u18 : ¬ P 16 := fun opp => cl439 u15 opp
  have u19 : P 20 := Classical.byContradiction fun opp => cl5 opp u16 u17 u3 u2
  have u20 : P 18 := Classical.byContradiction fun opp => cl4 u1 u18 u8 opp u6
  have u21 : ¬ P 25 := fun opp => cl398 u19 opp
  have u22 : ¬ P 26 := fun opp => cl427 u19 opp
  have u23 : ¬ P 27 := fun opp => cl422 u20 opp
  have u24 : ¬ P 28 := fun opp => cl423 u20 opp
  have u25 : ¬ P 29 := fun opp => cl424 u20 opp
  exact cl6 u21 u22 u23 u24 u25

private theorem rup519 (P : Nat → Prop)
    (cl364 : Clause364 P)
    (cl362 : Clause362 P)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl439 : Clause439 P)
    (cl440 : Clause440 P)
    (cl5 : Clause5 P)
    (cl4 : Clause4 P)
    (cl398 : Clause398 P)
    (cl427 : Clause427 P)
    (cl422 : Clause422 P)
    (cl423 : Clause423 P)
    (cl424 : Clause424 P)
    (cl6 : Clause6 P) : Clause519 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 24 := fun opp => cl364 opp arg2
  have u1 : ¬ P 23 := fun opp => cl362 opp arg2
  have u2 : ¬ P 21 := fun opp => cl435 arg0 opp
  have u3 : ¬ P 22 := fun opp => cl436 arg0 opp
  have u4 : ¬ P 16 := fun opp => cl439 arg0 opp
  have u5 : ¬ P 17 := fun opp => cl440 arg0 opp
  have u6 : P 20 := Classical.byContradiction fun opp => cl5 opp u2 u3 u1 u0
  have u7 : P 18 := Classical.byContradiction fun opp => cl4 arg1 u4 u5 opp arg3
  have u8 : ¬ P 25 := fun opp => cl398 u6 opp
  have u9 : ¬ P 26 := fun opp => cl427 u6 opp
  have u10 : ¬ P 27 := fun opp => cl422 u7 opp
  have u11 : ¬ P 28 := fun opp => cl423 u7 opp
  have u12 : ¬ P 29 := fun opp => cl424 u7 opp
  exact cl6 u8 u9 u10 u11 u12

private theorem rup520 (P : Nat → Prop)
    (cl393 : Clause393 P)
    (cl394 : Clause394 P)
    (cl2 : Clause2 P) : Clause520 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 7 := fun opp => cl393 arg0 opp
  have u1 : ¬ P 8 := fun opp => cl394 arg0 opp
  exact cl2 arg2 arg1 u0 u1 arg3

private theorem rup521 (P : Nat → Prop)
    (cl429 : Clause429 P)
    (cl430 : Clause430 P)
    (cl2 : Clause2 P) : Clause521 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 7 := fun opp => cl429 arg0 opp
  have u1 : ¬ P 8 := fun opp => cl430 arg0 opp
  exact cl2 arg2 arg1 u0 u1 arg3

private theorem rup522 (P : Nat → Prop)
    (cl520 : Clause520 P)
    (cl521 : Clause521 P)
    (cl1 : Clause1 P)
    (cl433 : Clause433 P)
    (cl434 : Clause434 P)
    (cl2 : Clause2 P) : Clause522 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 1 := fun opp => cl520 opp arg0 arg3 arg4
  have u1 : ¬ P 2 := fun opp => cl521 opp arg0 arg3 arg4
  have u2 : P 3 := Classical.byContradiction fun opp => cl1 arg1 u0 u1 opp arg2
  have u3 : ¬ P 7 := fun opp => cl433 u2 opp
  have u4 : ¬ P 8 := fun opp => cl434 u2 opp
  exact cl2 arg3 arg0 u3 u4 arg4

private theorem rup523 (P : Nat → Prop)
    (cl517 : Clause517 P)
    (cl182 : Clause182 P) : Clause523 P := by
  intro arg0 arg1 arg2
  have u0 : P 11 := Classical.byContradiction fun opp => cl517 arg1 arg0 opp arg2
  exact cl182 arg1 u0

private theorem rup524 (P : Nat → Prop)
    (cl184 : Clause184 P)
    (cl523 : Clause523 P) : Clause524 P := by
  intro arg0 arg1
  have u0 : ¬ P 13 := fun opp => cl184 arg0 opp
  exact cl523 u0 arg0 arg1

private theorem rup525 (P : Nat → Prop)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl241 : Clause241 P)
    (cl237 : Clause237 P)
    (cl236 : Clause236 P)
    (cl239 : Clause239 P)
    (cl240 : Clause240 P)
    (cl12 : Clause12 P) : Clause525 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 149 := fun opp => cl124 opp
  have u1 : ¬ P 148 := fun opp => cl123 opp
  have u2 : ¬ P 141 := fun opp => cl117 opp
  have u3 : ¬ P 140 := fun opp => cl116 opp
  have u4 : ¬ P 137 := fun opp => cl115 opp
  have u5 : ¬ P 136 := fun opp => cl114 opp
  have u6 : ¬ P 135 := fun opp => cl113 opp
  have u7 : ¬ P 134 := fun opp => cl112 opp
  have u8 : ¬ P 133 := fun opp => cl111 opp
  have u9 : ¬ P 132 := fun opp => cl110 opp
  have u10 : ¬ P 131 := fun opp => cl109 opp
  have u11 : ¬ P 130 := fun opp => cl108 opp
  have u12 : ¬ P 146 := fun opp => cl241 opp arg4
  have u13 : ¬ P 142 := fun opp => cl237 opp arg4
  have u14 : ¬ P 138 := fun opp => cl236 opp arg4
  have u15 : ¬ P 144 := fun opp => cl239 arg0 opp
  have u16 : ¬ P 145 := fun opp => cl240 arg0 opp
  exact cl12 u11 u10 u9 u8 u7 u6 u5 u4 u14 arg1 u3 u2 u13 arg2 u15 u16 u12 arg3 u1 u0

private theorem rup526 (P : Nat → Prop)
    (cl380 : Clause380 P)
    (cl383 : Clause383 P)
    (cl2 : Clause2 P) : Clause526 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 7 := fun opp => cl380 opp arg0
  have u1 : ¬ P 8 := fun opp => cl383 opp arg0
  exact cl2 arg1 arg2 u0 u1 arg3

private theorem rup527 (P : Nat → Prop)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl387 : Clause387 P)
    (cl375 : Clause375 P)
    (cl221 : Clause221 P)
    (cl402 : Clause402 P)
    (cl519 : Clause519 P)
    (cl522 : Clause522 P)
    (cl181 : Clause181 P)
    (cl526 : Clause526 P)
    (cl3 : Clause3 P)
    (cl381 : Clause381 P)
    (cl516 : Clause516 P) : Clause527 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 14 := fun opp => cl185 opp arg2
  have u1 : ¬ P 6 := fun opp => cl524 opp u0
  have u2 : ¬ P 9 := fun opp => cl387 opp arg3
  have u3 : ¬ P 19 := fun opp => cl375 opp arg3
  have u4 : ¬ P 15 := fun opp => cl221 opp arg0
  have u5 : ¬ P 5 := fun opp => cl402 opp arg0
  have u6 : ¬ P 4 := fun opp => cl519 opp u4 arg2 u3
  have u7 : P 0 := Classical.byContradiction fun opp => cl522 u1 opp u6 u5 u2
  have u8 : ¬ P 10 := fun opp => cl181 u7 opp
  have u9 : ¬ P 12 := fun opp => cl526 opp u5 u1 u2
  have u10 : P 13 := Classical.byContradiction fun opp => cl3 u8 arg1 u9 opp u0
  have u11 : ¬ P 7 := fun opp => cl381 opp u10
  exact cl516 u10 u11 u5 u2

private theorem rup528 (P : Nat → Prop)
    (cl387 : Clause387 P)
    (cl375 : Clause375 P)
    (cl381 : Clause381 P)
    (cl426 : Clause426 P)
    (cl432 : Clause432 P)
    (cl516 : Clause516 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl396 : Clause396 P)
    (cl1 : Clause1 P)
    (cl519 : Clause519 P) : Clause528 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 9 := fun opp => cl387 opp arg2
  have u1 : ¬ P 19 := fun opp => cl375 opp arg2
  have u2 : ¬ P 7 := fun opp => cl381 opp arg0
  have u3 : ¬ P 2 := fun opp => cl426 opp arg0
  have u4 : ¬ P 3 := fun opp => cl432 opp arg0
  have u5 : P 5 := Classical.byContradiction fun opp => cl516 arg0 u2 opp u0
  have u6 : ¬ P 0 := fun opp => cl180 opp u5
  have u7 : ¬ P 1 := fun opp => cl392 opp u5
  have u8 : ¬ P 15 := fun opp => cl396 u5 opp
  have u9 : P 4 := Classical.byContradiction fun opp => cl1 u6 u7 u3 u4 opp
  exact cl519 u9 u8 arg1 u1

private theorem rup529 (P : Nat → Prop)
    (cl185 : Clause185 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl395 : Clause395 P)
    (cl396 : Clause396 P)
    (cl3 : Clause3 P)
    (cl519 : Clause519 P)
    (cl425 : Clause425 P)
    (cl431 : Clause431 P)
    (cl1 : Clause1 P) : Clause529 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 14 := fun opp => cl185 opp arg3
  have u1 : ¬ P 0 := fun opp => cl180 opp arg0
  have u2 : ¬ P 1 := fun opp => cl392 opp arg0
  have u3 : ¬ P 10 := fun opp => cl395 arg0 opp
  have u4 : ¬ P 15 := fun opp => cl396 arg0 opp
  have u5 : P 12 := Classical.byContradiction fun opp => cl3 u3 arg2 opp arg1 u0
  have u6 : ¬ P 4 := fun opp => cl519 opp u4 arg3 arg4
  have u7 : ¬ P 2 := fun opp => cl425 opp u5
  have u8 : ¬ P 3 := fun opp => cl431 opp u5
  exact cl1 u1 u2 u7 u8 u6

private theorem rup530 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl302 : Clause302 P)
    (cl199 : Clause199 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl406 : Clause406 P)
    (cl405 : Clause405 P)
    (cl387 : Clause387 P)
    (cl375 : Clause375 P)
    (cl360 : Clause360 P)
    (cl359 : Clause359 P)
    (cl323 : Clause323 P)
    (cl268 : Clause268 P)
    (cl245 : Clause245 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl235 : Clause235 P)
    (cl247 : Clause247 P)
    (cl274 : Clause274 P)
    (cl301 : Clause301 P)
    (cl15 : Clause15 P)
    (cl20 : Clause20 P)
    (cl192 : Clause192 P)
    (cl335 : Clause335 P)
    (cl413 : Clause413 P)
    (cl340 : Clause340 P)
    (cl513 : Clause513 P)
    (cl514 : Clause514 P)
    (cl515 : Clause515 P)
    (cl7 : Clause7 P)
    (cl185 : Clause185 P)
    (cl254 : Clause254 P)
    (cl256 : Clause256 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl8 : Clause8 P)
    (cl11 : Clause11 P)
    (cl257 : Clause257 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl455 : Clause455 P)
    (cl17 : Clause17 P)
    (cl289 : Clause289 P)
    (cl524 : Clause524 P)
    (cl525 : Clause525 P)
    (cl528 : Clause528 P)
    (cl529 : Clause529 P)
    (cl526 : Clause526 P)
    (cl3 : Clause3 P)
    (cl181 : Clause181 P)
    (cl522 : Clause522 P)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl519 : Clause519 P)
    (cl5 : Clause5 P)
    (cl194 : Clause194 P) : Clause530 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 129 := fun opp => cl41 opp
  have u29 : ¬ P 128 := fun opp => cl40 opp
  have u30 : ¬ P 125 := fun opp => cl107 opp
  have u31 : ¬ P 124 := fun opp => cl106 opp
  have u32 : ¬ P 121 := fun opp => cl39 opp
  have u33 : ¬ P 120 := fun opp => cl38 opp
  have u34 : ¬ P 117 := fun opp => cl37 opp
  have u35 : ¬ P 116 := fun opp => cl36 opp
  have u36 : ¬ P 115 := fun opp => cl35 opp
  have u37 : ¬ P 114 := fun opp => cl34 opp
  have u38 : ¬ P 113 := fun opp => cl33 opp
  have u39 : ¬ P 112 := fun opp => cl32 opp
  have u40 : ¬ P 111 := fun opp => cl31 opp
  have u41 : ¬ P 110 := fun opp => cl30 opp
  have u42 : ¬ P 234 := fun opp => cl175 opp
  have u43 : ¬ P 233 := fun opp => cl174 opp
  have u44 : ¬ P 230 := fun opp => cl173 opp
  have u45 : ¬ P 229 := fun opp => cl154 opp
  have u46 : ¬ P 226 := fun opp => cl153 opp
  have u47 : ¬ P 225 := fun opp => cl152 opp
  have u48 : ¬ P 220 := fun opp => cl164 opp
  have u49 : ¬ P 222 := fun opp => cl128 opp
  have u50 : ¬ P 221 := fun opp => cl127 opp
  have u51 : ¬ P 219 := fun opp => cl122 opp
  have u52 : ¬ P 218 := fun opp => cl121 opp
  have u53 : ¬ P 217 := fun opp => cl120 opp
  have u54 : ¬ P 216 := fun opp => cl119 opp
  have u55 : ¬ P 215 := fun opp => cl118 opp
  have u56 : ¬ P 192 := fun opp => cl302 opp arg1
  have u57 : ¬ P 277 := fun opp => cl199 opp arg1
  have u58 : ¬ P 122 := fun opp => cl352 opp arg2
  have u59 : ¬ P 118 := fun opp => cl255 opp arg2
  have u60 : ¬ P 62 := fun opp => cl406 opp arg3
  have u61 : ¬ P 223 := fun opp => cl405 opp arg3
  have u62 : ¬ P 9 := fun opp => cl387 opp arg3
  have u63 : ¬ P 19 := fun opp => cl375 opp arg3
  have u64 : ¬ P 278 := fun opp => cl360 opp arg3
  have u65 : ¬ P 66 := fun opp => cl359 opp arg3
  have u66 : ¬ P 193 := fun opp => cl323 opp arg3
  have u67 : ¬ P 279 := fun opp => cl268 opp arg3
  have u68 : ¬ P 126 := fun opp => cl245 opp arg3
  have u69 : ¬ P 231 := fun opp => cl244 opp arg3
  have u70 : ¬ P 227 := fun opp => cl243 opp arg3
  have u71 : ¬ P 58 := fun opp => cl235 opp arg3
  have u72 : ¬ P 190 := fun opp => cl247 opp arg0
  have u73 : ¬ P 191 := fun opp => cl274 opp arg0
  have u74 : ¬ P 275 := fun opp => cl301 opp arg0
  have u75 : P 194 := Classical.byContradiction fun opp => cl15 u72 u73 u56 u66 opp
  have u76 : P 276 := Classical.byContradiction fun opp => cl20 u74 opp u57 u64 u67
  have u77 : ¬ P 46 := fun opp => cl192 opp u75
  have u78 : ¬ P 42 := fun opp => cl335 opp u75
  have u79 : ¬ P 38 := fun opp => cl413 opp u75
  have u80 : ¬ P 59 := fun opp => cl340 opp u76
  have u81 : ¬ P 127 := fun opp => cl513 opp u80 u79 u78 u77 arg3
  have u82 : ¬ P 47 := fun opp => cl514 opp u80 arg3
  have u83 : ¬ P 43 := fun opp => cl515 opp u81 arg2 u68
  have u84 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u79 opp u5 u4 u78 u83 u3 u2 u77 u82 u1 u0
  have u85 : ¬ P 14 := fun opp => cl185 opp u84
  have u86 : ¬ P 63 := fun opp => cl254 u84 opp
  have u87 : ¬ P 119 := fun opp => cl256 u84 opp
  have u88 : ¬ P 23 := fun opp => cl362 opp u84
  have u89 : ¬ P 24 := fun opp => cl364 opp u84
  have u90 : P 67 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u71 u80 u19 u18 u60 u86 u17 u16 u65 opp u15 u14
  have u91 : P 123 := Classical.byContradiction fun opp => cl11 u41 u40 u39 u38 u37 u36 u35 u34 u59 u87 u33 u32 u58 opp u31 u30 u68 u81 u29 u28
  have u92 : ¬ P 147 := fun opp => cl257 u90 opp
  have u93 : ¬ P 143 := fun opp => cl238 u91 opp
  have u94 : ¬ P 228 := fun opp => cl277 u91 opp
  have u95 : ¬ P 232 := fun opp => cl455 u84 u91 opp
  have u96 : P 224 := Classical.byContradiction fun opp => cl17 u55 u54 u53 u52 u51 u48 u50 u49 u61 opp u47 u46 u70 u94 u45 u44 u69 u95 u43 u42
  have u97 : ¬ P 139 := fun opp => cl289 opp u96
  have u98 : ¬ P 6 := fun opp => cl524 opp u85
  have u99 : ¬ P 11 := fun opp => cl525 opp u97 u93 u92 arg3
  have u100 : ¬ P 13 := fun opp => cl528 opp u84 arg3
  have u101 : ¬ P 5 := fun opp => cl529 opp u100 u99 u84 u63
  have u102 : ¬ P 12 := fun opp => cl526 opp u101 u98 u62
  have u103 : P 10 := Classical.byContradiction fun opp => cl3 opp u99 u102 u100 u85
  have u104 : ¬ P 0 := fun opp => cl181 opp u103
  have u105 : P 4 := Classical.byContradiction fun opp => cl522 u98 u104 opp u101 u62
  have u106 : ¬ P 21 := fun opp => cl435 u105 opp
  have u107 : ¬ P 22 := fun opp => cl436 u105 opp
  have u108 : P 15 := Classical.byContradiction fun opp => cl519 u105 opp u84 u63
  have u109 : P 20 := Classical.byContradiction fun opp => cl5 opp u106 u107 u88 u89
  exact cl194 u108 u109

private theorem rup531 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl406 : Clause406 P)
    (cl405 : Clause405 P)
    (cl387 : Clause387 P)
    (cl375 : Clause375 P)
    (cl359 : Clause359 P)
    (cl245 : Clause245 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl235 : Clause235 P)
    (cl185 : Clause185 P)
    (cl214 : Clause214 P)
    (cl254 : Clause254 P)
    (cl256 : Clause256 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl524 : Clause524 P)
    (cl8 : Clause8 P)
    (cl526 : Clause526 P)
    (cl257 : Clause257 P)
    (cl258 : Clause258 P)
    (cl11 : Clause11 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl455 : Clause455 P)
    (cl17 : Clause17 P)
    (cl289 : Clause289 P)
    (cl525 : Clause525 P)
    (cl3 : Clause3 P)
    (cl181 : Clause181 P)
    (cl522 : Clause522 P)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl519 : Clause519 P)
    (cl5 : Clause5 P)
    (cl194 : Clause194 P) : Clause531 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 129 := fun opp => cl41 opp
  have u15 : ¬ P 128 := fun opp => cl40 opp
  have u16 : ¬ P 125 := fun opp => cl107 opp
  have u17 : ¬ P 124 := fun opp => cl106 opp
  have u18 : ¬ P 121 := fun opp => cl39 opp
  have u19 : ¬ P 120 := fun opp => cl38 opp
  have u20 : ¬ P 117 := fun opp => cl37 opp
  have u21 : ¬ P 116 := fun opp => cl36 opp
  have u22 : ¬ P 115 := fun opp => cl35 opp
  have u23 : ¬ P 114 := fun opp => cl34 opp
  have u24 : ¬ P 113 := fun opp => cl33 opp
  have u25 : ¬ P 112 := fun opp => cl32 opp
  have u26 : ¬ P 111 := fun opp => cl31 opp
  have u27 : ¬ P 110 := fun opp => cl30 opp
  have u28 : ¬ P 234 := fun opp => cl175 opp
  have u29 : ¬ P 233 := fun opp => cl174 opp
  have u30 : ¬ P 230 := fun opp => cl173 opp
  have u31 : ¬ P 229 := fun opp => cl154 opp
  have u32 : ¬ P 226 := fun opp => cl153 opp
  have u33 : ¬ P 225 := fun opp => cl152 opp
  have u34 : ¬ P 220 := fun opp => cl164 opp
  have u35 : ¬ P 222 := fun opp => cl128 opp
  have u36 : ¬ P 221 := fun opp => cl127 opp
  have u37 : ¬ P 219 := fun opp => cl122 opp
  have u38 : ¬ P 218 := fun opp => cl121 opp
  have u39 : ¬ P 217 := fun opp => cl120 opp
  have u40 : ¬ P 216 := fun opp => cl119 opp
  have u41 : ¬ P 215 := fun opp => cl118 opp
  have u42 : ¬ P 122 := fun opp => cl352 opp arg3
  have u43 : ¬ P 118 := fun opp => cl255 opp arg3
  have u44 : ¬ P 62 := fun opp => cl406 opp arg4
  have u45 : ¬ P 223 := fun opp => cl405 opp arg4
  have u46 : ¬ P 9 := fun opp => cl387 opp arg4
  have u47 : ¬ P 19 := fun opp => cl375 opp arg4
  have u48 : ¬ P 66 := fun opp => cl359 opp arg4
  have u49 : ¬ P 126 := fun opp => cl245 opp arg4
  have u50 : ¬ P 231 := fun opp => cl244 opp arg4
  have u51 : ¬ P 227 := fun opp => cl243 opp arg4
  have u52 : ¬ P 58 := fun opp => cl235 opp arg4
  have u53 : ¬ P 14 := fun opp => cl185 opp arg0
  have u54 : ¬ P 59 := fun opp => cl214 arg0 opp
  have u55 : ¬ P 63 := fun opp => cl254 arg0 opp
  have u56 : ¬ P 119 := fun opp => cl256 arg0 opp
  have u57 : ¬ P 23 := fun opp => cl362 opp arg0
  have u58 : ¬ P 24 := fun opp => cl364 opp arg0
  have u59 : ¬ P 6 := fun opp => cl524 opp u53
  have u60 : P 67 := Classical.byContradiction fun opp => cl8 u13 u6 u12 u7 u11 u10 u9 u8 u52 u54 u5 u4 u44 u55 u3 u2 u48 opp u1 u0
  have u61 : ¬ P 12 := fun opp => cl526 opp arg1 u59 u46
  have u62 : ¬ P 147 := fun opp => cl257 u60 opp
  have u63 : ¬ P 127 := fun opp => cl258 u60 opp
  have u64 : P 123 := Classical.byContradiction fun opp => cl11 u27 u26 u25 u24 u23 u22 u21 u20 u43 u56 u19 u18 u42 opp u17 u16 u49 u63 u15 u14
  have u65 : ¬ P 143 := fun opp => cl238 u64 opp
  have u66 : ¬ P 228 := fun opp => cl277 u64 opp
  have u67 : ¬ P 232 := fun opp => cl455 arg0 u64 opp
  have u68 : P 224 := Classical.byContradiction fun opp => cl17 u41 u40 u39 u38 u37 u34 u36 u35 u45 opp u33 u32 u51 u66 u31 u30 u50 u67 u29 u28
  have u69 : ¬ P 139 := fun opp => cl289 opp u68
  have u70 : ¬ P 11 := fun opp => cl525 opp u69 u65 u62 arg4
  have u71 : P 10 := Classical.byContradiction fun opp => cl3 opp u70 u61 arg2 u53
  have u72 : ¬ P 0 := fun opp => cl181 opp u71
  have u73 : P 4 := Classical.byContradiction fun opp => cl522 u59 u72 opp arg1 u46
  have u74 : ¬ P 21 := fun opp => cl435 u73 opp
  have u75 : ¬ P 22 := fun opp => cl436 u73 opp
  have u76 : P 15 := Classical.byContradiction fun opp => cl519 u73 opp arg0 u47
  have u77 : P 20 := Classical.byContradiction fun opp => cl5 opp u74 u75 u57 u58
  exact cl194 u76 u77

private theorem rup532 (P : Nat → Prop)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl437 : Clause437 P)
    (cl438 : Clause438 P)
    (cl439 : Clause439 P)
    (cl440 : Clause440 P)
    (cl5 : Clause5 P)
    (cl194 : Clause194 P)
    (cl398 : Clause398 P)
    (cl427 : Clause427 P)
    (cl4 : Clause4 P)
    (cl422 : Clause422 P)
    (cl423 : Clause423 P)
    (cl424 : Clause424 P)
    (cl6 : Clause6 P) : Clause532 P := by
  intro arg0 arg1
  have u0 : ¬ P 21 := fun opp => cl435 arg0 opp
  have u1 : ¬ P 22 := fun opp => cl436 arg0 opp
  have u2 : ¬ P 23 := fun opp => cl437 arg0 opp
  have u3 : ¬ P 24 := fun opp => cl438 arg0 opp
  have u4 : ¬ P 16 := fun opp => cl439 arg0 opp
  have u5 : ¬ P 17 := fun opp => cl440 arg0 opp
  have u6 : P 20 := Classical.byContradiction fun opp => cl5 opp u0 u1 u2 u3
  have u7 : ¬ P 15 := fun opp => cl194 opp u6
  have u8 : ¬ P 25 := fun opp => cl398 u6 opp
  have u9 : ¬ P 26 := fun opp => cl427 u6 opp
  have u10 : P 18 := Classical.byContradiction fun opp => cl4 u7 u4 u5 opp arg1
  have u11 : ¬ P 27 := fun opp => cl422 u10 opp
  have u12 : ¬ P 28 := fun opp => cl423 u10 opp
  have u13 : ¬ P 29 := fun opp => cl424 u10 opp
  exact cl6 u8 u9 u11 u12 u13

private theorem rup533 (P : Nat → Prop)
    (cl302 : Clause302 P)
    (cl199 : Clause199 P)
    (cl360 : Clause360 P)
    (cl323 : Clause323 P)
    (cl268 : Clause268 P)
    (cl365 : Clause365 P)
    (cl413 : Clause413 P)
    (cl20 : Clause20 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P) : Clause533 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 192 := fun opp => cl302 opp arg2
  have u1 : ¬ P 277 := fun opp => cl199 opp arg2
  have u2 : ¬ P 278 := fun opp => cl360 opp arg3
  have u3 : ¬ P 193 := fun opp => cl323 opp arg3
  have u4 : ¬ P 279 := fun opp => cl268 opp arg3
  have u5 : ¬ P 276 := fun opp => cl365 arg0 opp
  have u6 : ¬ P 194 := fun opp => cl413 arg0 opp
  have u7 : P 275 := Classical.byContradiction fun opp => cl20 opp u5 u1 u2 u4
  have u8 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u0 u3 u6
  exact cl196 u8 u7

private theorem rup534 (P : Nat → Prop)
    (cl302 : Clause302 P)
    (cl199 : Clause199 P)
    (cl360 : Clause360 P)
    (cl323 : Clause323 P)
    (cl268 : Clause268 P)
    (cl335 : Clause335 P)
    (cl366 : Clause366 P)
    (cl15 : Clause15 P)
    (cl20 : Clause20 P)
    (cl196 : Clause196 P) : Clause534 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 192 := fun opp => cl302 opp arg2
  have u1 : ¬ P 277 := fun opp => cl199 opp arg2
  have u2 : ¬ P 278 := fun opp => cl360 opp arg3
  have u3 : ¬ P 193 := fun opp => cl323 opp arg3
  have u4 : ¬ P 279 := fun opp => cl268 opp arg3
  have u5 : ¬ P 194 := fun opp => cl335 arg0 opp
  have u6 : ¬ P 276 := fun opp => cl366 arg0 opp
  have u7 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u0 u3 u5
  have u8 : P 275 := Classical.byContradiction fun opp => cl20 opp u6 u1 u2 u4
  exact cl196 u7 u8

private theorem rup535 (P : Nat → Prop)
    (cl360 : Clause360 P)
    (cl268 : Clause268 P)
    (cl196 : Clause196 P)
    (cl197 : Clause197 P)
    (cl20 : Clause20 P) : Clause535 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 278 := fun opp => cl360 opp arg2
  have u1 : ¬ P 279 := fun opp => cl268 opp arg2
  have u2 : ¬ P 275 := fun opp => cl196 arg0 opp
  have u3 : ¬ P 276 := fun opp => cl197 arg0 opp
  exact cl20 u2 u3 arg1 u0 u1

private theorem rup536 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl193 : Clause193 P)
    (cl188 : Clause188 P)
    (cl189 : Clause189 P)
    (cl269 : Clause269 P)
    (cl410 : Clause410 P)
    (cl7 : Clause7 P) : Clause536 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 47 := fun opp => cl193 arg1 opp
  have u15 : ¬ P 43 := fun opp => cl188 arg1 opp
  have u16 : ¬ P 46 := fun opp => cl189 opp arg0
  have u17 : ¬ P 38 := fun opp => cl269 opp arg0
  have u18 : ¬ P 42 := fun opp => cl410 opp arg0
  exact cl7 u13 u12 u11 u10 u9 u8 u7 u6 u17 arg2 u5 u4 u18 u15 u3 u2 u16 u14 u1 u0

private theorem rup537 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl199 : Clause199 P)
    (cl535 : Clause535 P)
    (cl302 : Clause302 P)
    (cl323 : Clause323 P)
    (cl188 : Clause188 P)
    (cl193 : Clause193 P)
    (cl536 : Clause536 P)
    (cl533 : Clause533 P)
    (cl534 : Clause534 P)
    (cl15 : Clause15 P)
    (cl7 : Clause7 P)
    (cl192 : Clause192 P) : Clause537 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 277 := fun opp => cl199 opp arg2
  have u15 : ¬ P 190 := fun opp => cl535 opp u14 arg3
  have u16 : ¬ P 192 := fun opp => cl302 opp arg2
  have u17 : ¬ P 193 := fun opp => cl323 opp arg3
  have u18 : ¬ P 43 := fun opp => cl188 arg0 opp
  have u19 : ¬ P 47 := fun opp => cl193 arg0 opp
  have u20 : ¬ P 191 := fun opp => cl536 opp arg0 arg1
  have u21 : ¬ P 38 := fun opp => cl533 opp u20 arg2 arg3
  have u22 : ¬ P 42 := fun opp => cl534 opp u20 arg2 arg3
  have u23 : P 194 := Classical.byContradiction fun opp => cl15 u15 u20 u16 u17 opp
  have u24 : P 46 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u21 arg1 u5 u4 u22 u18 u3 u2 opp u19 u1 u0
  exact cl192 u24 u23

private theorem rup538 (P : Nat → Prop)
    (cl342 : Clause342 P)
    (cl195 : Clause195 P)
    (cl422 : Clause422 P)
    (cl423 : Clause423 P)
    (cl424 : Clause424 P)
    (cl6 : Clause6 P)
    (cl398 : Clause398 P)
    (cl370 : Clause370 P)
    (cl371 : Clause371 P)
    (cl372 : Clause372 P)
    (cl5 : Clause5 P) : Clause538 P := by
  intro arg0 arg1
  have u0 : ¬ P 26 := fun opp => cl342 arg1 opp
  have u1 : ¬ P 21 := fun opp => cl195 arg1 opp
  have u2 : ¬ P 27 := fun opp => cl422 arg0 opp
  have u3 : ¬ P 28 := fun opp => cl423 arg0 opp
  have u4 : ¬ P 29 := fun opp => cl424 arg0 opp
  have u5 : P 25 := Classical.byContradiction fun opp => cl6 opp u0 u2 u3 u4
  have u6 : ¬ P 20 := fun opp => cl398 opp u5
  have u7 : ¬ P 22 := fun opp => cl370 arg0 opp
  have u8 : ¬ P 23 := fun opp => cl371 arg0 opp
  have u9 : ¬ P 24 := fun opp => cl372 arg0 opp
  exact cl5 u6 u1 u7 u8 u9

private theorem rup539 (P : Nat → Prop)
    (cl260 : Clause260 P)
    (cl515 : Clause515 P) : Clause539 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 127 := fun opp => cl260 arg0 opp
  exact cl515 arg0 u0 arg1 arg2

private theorem rup540 (P : Nat → Prop)
    (cl269 : Clause269 P)
    (cl533 : Clause533 P) : Clause540 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 191 := fun opp => cl269 arg0 opp
  exact cl533 arg0 u0 arg1 arg2

private theorem rup541 (P : Nat → Prop)
    (cl410 : Clause410 P)
    (cl534 : Clause534 P) : Clause541 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 191 := fun opp => cl410 arg0 opp
  exact cl534 arg0 u0 arg1 arg2

private theorem rup542 (P : Nat → Prop)
    (cl189 : Clause189 P)
    (cl192 : Clause192 P)
    (cl15 : Clause15 P) : Clause542 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 191 := fun opp => cl189 arg0 opp
  have u1 : ¬ P 194 := fun opp => cl192 arg0 opp
  exact cl15 arg1 u0 arg2 arg3 u1

private theorem rup543 (P : Nat → Prop)
    (cl360 : Clause360 P)
    (cl268 : Clause268 P)
    (cl514 : Clause514 P)
    (cl340 : Clause340 P)
    (cl463 : Clause463 P)
    (cl20 : Clause20 P) : Clause543 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 278 := fun opp => cl360 opp arg2
  have u1 : ¬ P 279 := fun opp => cl268 opp arg2
  have u2 : P 59 := Classical.byContradiction fun opp => cl514 arg0 opp arg2
  have u3 : ¬ P 276 := fun opp => cl340 u2 opp
  have u4 : ¬ P 275 := fun opp => cl463 arg0 u2 opp
  exact cl20 u4 u3 arg1 u0 u1

private theorem rup544 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl245 : Clause245 P)
    (cl539 : Clause539 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl406 : Clause406 P)
    (cl405 : Clause405 P)
    (cl375 : Clause375 P)
    (cl359 : Clause359 P)
    (cl323 : Clause323 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl235 : Clause235 P)
    (cl199 : Clause199 P)
    (cl302 : Clause302 P)
    (cl535 : Clause535 P)
    (cl540 : Clause540 P)
    (cl541 : Clause541 P)
    (cl542 : Clause542 P)
    (cl543 : Clause543 P)
    (cl7 : Clause7 P)
    (cl214 : Clause214 P)
    (cl254 : Clause254 P)
    (cl256 : Clause256 P)
    (cl513 : Clause513 P)
    (cl8 : Clause8 P)
    (cl11 : Clause11 P)
    (cl257 : Clause257 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl455 : Clause455 P)
    (cl17 : Clause17 P)
    (cl289 : Clause289 P)
    (cl528 : Clause528 P)
    (cl531 : Clause531 P)
    (cl525 : Clause525 P)
    (cl529 : Clause529 P) : Clause544 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 129 := fun opp => cl41 opp
  have u29 : ¬ P 128 := fun opp => cl40 opp
  have u30 : ¬ P 125 := fun opp => cl107 opp
  have u31 : ¬ P 124 := fun opp => cl106 opp
  have u32 : ¬ P 121 := fun opp => cl39 opp
  have u33 : ¬ P 120 := fun opp => cl38 opp
  have u34 : ¬ P 117 := fun opp => cl37 opp
  have u35 : ¬ P 116 := fun opp => cl36 opp
  have u36 : ¬ P 115 := fun opp => cl35 opp
  have u37 : ¬ P 114 := fun opp => cl34 opp
  have u38 : ¬ P 113 := fun opp => cl33 opp
  have u39 : ¬ P 112 := fun opp => cl32 opp
  have u40 : ¬ P 111 := fun opp => cl31 opp
  have u41 : ¬ P 110 := fun opp => cl30 opp
  have u42 : ¬ P 234 := fun opp => cl175 opp
  have u43 : ¬ P 233 := fun opp => cl174 opp
  have u44 : ¬ P 230 := fun opp => cl173 opp
  have u45 : ¬ P 229 := fun opp => cl154 opp
  have u46 : ¬ P 226 := fun opp => cl153 opp
  have u47 : ¬ P 225 := fun opp => cl152 opp
  have u48 : ¬ P 220 := fun opp => cl164 opp
  have u49 : ¬ P 222 := fun opp => cl128 opp
  have u50 : ¬ P 221 := fun opp => cl127 opp
  have u51 : ¬ P 219 := fun opp => cl122 opp
  have u52 : ¬ P 218 := fun opp => cl121 opp
  have u53 : ¬ P 217 := fun opp => cl120 opp
  have u54 : ¬ P 216 := fun opp => cl119 opp
  have u55 : ¬ P 215 := fun opp => cl118 opp
  have u56 : ¬ P 126 := fun opp => cl245 opp arg2
  have u57 : ¬ P 43 := fun opp => cl539 opp arg1 u56
  have u58 : ¬ P 122 := fun opp => cl352 opp arg1
  have u59 : ¬ P 118 := fun opp => cl255 opp arg1
  have u60 : ¬ P 62 := fun opp => cl406 opp arg2
  have u61 : ¬ P 223 := fun opp => cl405 opp arg2
  have u62 : ¬ P 19 := fun opp => cl375 opp arg2
  have u63 : ¬ P 66 := fun opp => cl359 opp arg2
  have u64 : ¬ P 193 := fun opp => cl323 opp arg2
  have u65 : ¬ P 231 := fun opp => cl244 opp arg2
  have u66 : ¬ P 227 := fun opp => cl243 opp arg2
  have u67 : ¬ P 58 := fun opp => cl235 opp arg2
  have u68 : ¬ P 277 := fun opp => cl199 opp arg0
  have u69 : ¬ P 192 := fun opp => cl302 opp arg0
  have u70 : ¬ P 190 := fun opp => cl535 opp u68 arg2
  have u71 : ¬ P 38 := fun opp => cl540 opp arg0 arg2
  have u72 : ¬ P 42 := fun opp => cl541 opp arg0 arg2
  have u73 : ¬ P 46 := fun opp => cl542 opp u70 u69 u64
  have u74 : ¬ P 47 := fun opp => cl543 opp u68 arg2
  have u75 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u71 opp u5 u4 u72 u57 u3 u2 u73 u74 u1 u0
  have u76 : ¬ P 59 := fun opp => cl214 u75 opp
  have u77 : ¬ P 63 := fun opp => cl254 u75 opp
  have u78 : ¬ P 119 := fun opp => cl256 u75 opp
  have u79 : ¬ P 127 := fun opp => cl513 opp u76 u71 u72 u73 arg2
  have u80 : P 67 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u67 u76 u19 u18 u60 u77 u17 u16 u63 opp u15 u14
  have u81 : P 123 := Classical.byContradiction fun opp => cl11 u41 u40 u39 u38 u37 u36 u35 u34 u59 u78 u33 u32 u58 opp u31 u30 u56 u79 u29 u28
  have u82 : ¬ P 147 := fun opp => cl257 u80 opp
  have u83 : ¬ P 143 := fun opp => cl238 u81 opp
  have u84 : ¬ P 228 := fun opp => cl277 u81 opp
  have u85 : ¬ P 232 := fun opp => cl455 u75 u81 opp
  have u86 : P 224 := Classical.byContradiction fun opp => cl17 u55 u54 u53 u52 u51 u48 u50 u49 u61 opp u47 u46 u66 u84 u45 u44 u65 u85 u43 u42
  have u87 : ¬ P 139 := fun opp => cl289 opp u86
  have u88 : ¬ P 13 := fun opp => cl528 opp u75 arg2
  have u89 : P 5 := Classical.byContradiction fun opp => cl531 u75 opp u88 arg1 arg2
  have u90 : ¬ P 11 := fun opp => cl525 opp u87 u83 u82 arg2
  exact cl529 u89 u88 u90 u75 u62

private theorem rup545 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl352 : Clause352 P)
    (cl255 : Clause255 P)
    (cl406 : Clause406 P)
    (cl405 : Clause405 P)
    (cl375 : Clause375 P)
    (cl359 : Clause359 P)
    (cl245 : Clause245 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl235 : Clause235 P)
    (cl214 : Clause214 P)
    (cl254 : Clause254 P)
    (cl256 : Clause256 P)
    (cl528 : Clause528 P)
    (cl531 : Clause531 P)
    (cl8 : Clause8 P)
    (cl529 : Clause529 P)
    (cl257 : Clause257 P)
    (cl258 : Clause258 P)
    (cl11 : Clause11 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl455 : Clause455 P)
    (cl525 : Clause525 P)
    (cl17 : Clause17 P)
    (cl289 : Clause289 P) : Clause545 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 129 := fun opp => cl41 opp
  have u15 : ¬ P 128 := fun opp => cl40 opp
  have u16 : ¬ P 125 := fun opp => cl107 opp
  have u17 : ¬ P 124 := fun opp => cl106 opp
  have u18 : ¬ P 121 := fun opp => cl39 opp
  have u19 : ¬ P 120 := fun opp => cl38 opp
  have u20 : ¬ P 117 := fun opp => cl37 opp
  have u21 : ¬ P 116 := fun opp => cl36 opp
  have u22 : ¬ P 115 := fun opp => cl35 opp
  have u23 : ¬ P 114 := fun opp => cl34 opp
  have u24 : ¬ P 113 := fun opp => cl33 opp
  have u25 : ¬ P 112 := fun opp => cl32 opp
  have u26 : ¬ P 111 := fun opp => cl31 opp
  have u27 : ¬ P 110 := fun opp => cl30 opp
  have u28 : ¬ P 234 := fun opp => cl175 opp
  have u29 : ¬ P 233 := fun opp => cl174 opp
  have u30 : ¬ P 230 := fun opp => cl173 opp
  have u31 : ¬ P 229 := fun opp => cl154 opp
  have u32 : ¬ P 226 := fun opp => cl153 opp
  have u33 : ¬ P 225 := fun opp => cl152 opp
  have u34 : ¬ P 220 := fun opp => cl164 opp
  have u35 : ¬ P 222 := fun opp => cl128 opp
  have u36 : ¬ P 221 := fun opp => cl127 opp
  have u37 : ¬ P 219 := fun opp => cl122 opp
  have u38 : ¬ P 218 := fun opp => cl121 opp
  have u39 : ¬ P 217 := fun opp => cl120 opp
  have u40 : ¬ P 216 := fun opp => cl119 opp
  have u41 : ¬ P 215 := fun opp => cl118 opp
  have u42 : ¬ P 122 := fun opp => cl352 opp arg1
  have u43 : ¬ P 118 := fun opp => cl255 opp arg1
  have u44 : ¬ P 62 := fun opp => cl406 opp arg2
  have u45 : ¬ P 223 := fun opp => cl405 opp arg2
  have u46 : ¬ P 19 := fun opp => cl375 opp arg2
  have u47 : ¬ P 66 := fun opp => cl359 opp arg2
  have u48 : ¬ P 126 := fun opp => cl245 opp arg2
  have u49 : ¬ P 231 := fun opp => cl244 opp arg2
  have u50 : ¬ P 227 := fun opp => cl243 opp arg2
  have u51 : ¬ P 58 := fun opp => cl235 opp arg2
  have u52 : ¬ P 59 := fun opp => cl214 arg0 opp
  have u53 : ¬ P 63 := fun opp => cl254 arg0 opp
  have u54 : ¬ P 119 := fun opp => cl256 arg0 opp
  have u55 : ¬ P 13 := fun opp => cl528 opp arg0 arg2
  have u56 : P 5 := Classical.byContradiction fun opp => cl531 arg0 opp u55 arg1 arg2
  have u57 : P 67 := Classical.byContradiction fun opp => cl8 u13 u6 u12 u7 u11 u10 u9 u8 u51 u52 u5 u4 u44 u53 u3 u2 u47 opp u1 u0
  have u58 : P 11 := Classical.byContradiction fun opp => cl529 u56 u55 opp arg0 u46
  have u59 : ¬ P 147 := fun opp => cl257 u57 opp
  have u60 : ¬ P 127 := fun opp => cl258 u57 opp
  have u61 : P 123 := Classical.byContradiction fun opp => cl11 u27 u26 u25 u24 u23 u22 u21 u20 u43 u54 u19 u18 u42 opp u17 u16 u48 u60 u15 u14
  have u62 : ¬ P 143 := fun opp => cl238 u61 opp
  have u63 : ¬ P 228 := fun opp => cl277 u61 opp
  have u64 : ¬ P 232 := fun opp => cl455 arg0 u61 opp
  have u65 : P 139 := Classical.byContradiction fun opp => cl525 u58 opp u62 u59 arg2
  have u66 : P 224 := Classical.byContradiction fun opp => cl17 u41 u40 u39 u38 u37 u34 u36 u35 u45 opp u33 u32 u50 u63 u31 u30 u49 u64 u29 u28
  exact cl289 u65 u66

private theorem rup546 (P : Nat → Prop)
    (cl323 : Clause323 P)
    (cl207 : Clause207 P)
    (cl300 : Clause300 P)
    (cl413 : Clause413 P)
    (cl535 : Clause535 P)
    (cl15 : Clause15 P) : Clause546 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl323 opp arg2
  have u1 : ¬ P 277 := fun opp => cl207 arg0 opp
  have u2 : ¬ P 192 := fun opp => cl300 arg0 opp
  have u3 : ¬ P 194 := fun opp => cl413 arg0 opp
  have u4 : ¬ P 190 := fun opp => cl535 opp u1 arg2
  exact cl15 u4 arg1 u2 u0 u3

private theorem rup547 (P : Nat → Prop)
    (cl323 : Clause323 P)
    (cl187 : Clause187 P)
    (cl222 : Clause222 P)
    (cl335 : Clause335 P)
    (cl535 : Clause535 P)
    (cl15 : Clause15 P) : Clause547 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl323 opp arg2
  have u1 : ¬ P 192 := fun opp => cl187 arg0 opp
  have u2 : ¬ P 277 := fun opp => cl222 arg0 opp
  have u3 : ¬ P 194 := fun opp => cl335 arg0 opp
  have u4 : ¬ P 190 := fun opp => cl535 opp u2 arg2
  exact cl15 u4 arg1 u1 u0 u3

private theorem rup548 (P : Nat → Prop)
    (cl323 : Clause323 P)
    (cl224 : Clause224 P)
    (cl420 : Clause420 P)
    (cl542 : Clause542 P)
    (cl535 : Clause535 P) : Clause548 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl323 opp arg1
  have u1 : ¬ P 277 := fun opp => cl224 arg0 opp
  have u2 : ¬ P 192 := fun opp => cl420 arg0 opp
  have u3 : P 190 := Classical.byContradiction fun opp => cl542 arg0 opp u2 u0
  exact cl535 u3 u1 arg1

private theorem rup549 (P : Nat → Prop)
    (cl269 : Clause269 P)
    (cl546 : Clause546 P) : Clause549 P := by
  intro arg0 arg1
  have u0 : ¬ P 191 := fun opp => cl269 arg0 opp
  exact cl546 arg0 u0 arg1

private theorem rup550 (P : Nat → Prop)
    (cl410 : Clause410 P)
    (cl547 : Clause547 P) : Clause550 P := by
  intro arg0 arg1
  have u0 : ¬ P 191 := fun opp => cl410 arg0 opp
  exact cl547 arg0 u0 arg1

private theorem rup551 (P : Nat → Prop)
    (cl172 : Clause172 P)
    (cl171 : Clause171 P)
    (cl168 : Clause168 P)
    (cl167 : Clause167 P)
    (cl83 : Clause83 P)
    (cl82 : Clause82 P)
    (cl81 : Clause81 P)
    (cl80 : Clause80 P)
    (cl79 : Clause79 P)
    (cl78 : Clause78 P)
    (cl77 : Clause77 P)
    (cl76 : Clause76 P)
    (cl399 : Clause399 P)
    (cl400 : Clause400 P)
    (cl16 : Clause16 P) : Clause551 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 214 := fun opp => cl172 opp
  have u1 : ¬ P 213 := fun opp => cl171 opp
  have u2 : ¬ P 206 := fun opp => cl168 opp
  have u3 : ¬ P 205 := fun opp => cl167 opp
  have u4 : ¬ P 202 := fun opp => cl83 opp
  have u5 : ¬ P 201 := fun opp => cl82 opp
  have u6 : ¬ P 200 := fun opp => cl81 opp
  have u7 : ¬ P 199 := fun opp => cl80 opp
  have u8 : ¬ P 198 := fun opp => cl79 opp
  have u9 : ¬ P 197 := fun opp => cl78 opp
  have u10 : ¬ P 196 := fun opp => cl77 opp
  have u11 : ¬ P 195 := fun opp => cl76 opp
  have u12 : ¬ P 209 := fun opp => cl399 arg0 opp
  have u13 : ¬ P 210 := fun opp => cl400 arg0 opp
  exact cl16 u11 u10 u9 u8 u7 u6 u5 u4 arg4 arg3 u3 u2 arg5 arg2 u12 u13 arg6 arg1 u1 u0

private theorem rup552 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl172 : Clause172 P)
    (cl171 : Clause171 P)
    (cl168 : Clause168 P)
    (cl167 : Clause167 P)
    (cl83 : Clause83 P)
    (cl82 : Clause82 P)
    (cl81 : Clause81 P)
    (cl80 : Clause80 P)
    (cl79 : Clause79 P)
    (cl78 : Clause78 P)
    (cl77 : Clause77 P)
    (cl76 : Clause76 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl375 : Clause375 P)
    (cl532 : Clause532 P)
    (cl387 : Clause387 P)
    (cl245 : Clause245 P)
    (cl206 : Clause206 P)
    (cl255 : Clause255 P)
    (cl352 : Clause352 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl539 : Clause539 P)
    (cl545 : Clause545 P)
    (cl7 : Clause7 P)
    (cl193 : Clause193 P)
    (cl246 : Clause246 P)
    (cl514 : Clause514 P)
    (cl543 : Clause543 P)
    (cl524 : Clause524 P)
    (cl348 : Clause348 P)
    (cl442 : Clause442 P)
    (cl11 : Clause11 P)
    (cl203 : Clause203 P)
    (cl446 : Clause446 P)
    (cl551 : Clause551 P)
    (cl522 : Clause522 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl16 : Clause16 P) : Clause552 P := by
  intro arg0 arg1
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 129 := fun opp => cl41 opp
  have u15 : ¬ P 128 := fun opp => cl40 opp
  have u16 : ¬ P 125 := fun opp => cl107 opp
  have u17 : ¬ P 124 := fun opp => cl106 opp
  have u18 : ¬ P 121 := fun opp => cl39 opp
  have u19 : ¬ P 120 := fun opp => cl38 opp
  have u20 : ¬ P 117 := fun opp => cl37 opp
  have u21 : ¬ P 116 := fun opp => cl36 opp
  have u22 : ¬ P 115 := fun opp => cl35 opp
  have u23 : ¬ P 114 := fun opp => cl34 opp
  have u24 : ¬ P 113 := fun opp => cl33 opp
  have u25 : ¬ P 112 := fun opp => cl32 opp
  have u26 : ¬ P 111 := fun opp => cl31 opp
  have u27 : ¬ P 110 := fun opp => cl30 opp
  have u28 : ¬ P 214 := fun opp => cl172 opp
  have u29 : ¬ P 213 := fun opp => cl171 opp
  have u30 : ¬ P 206 := fun opp => cl168 opp
  have u31 : ¬ P 205 := fun opp => cl167 opp
  have u32 : ¬ P 202 := fun opp => cl83 opp
  have u33 : ¬ P 201 := fun opp => cl82 opp
  have u34 : ¬ P 200 := fun opp => cl81 opp
  have u35 : ¬ P 199 := fun opp => cl80 opp
  have u36 : ¬ P 198 := fun opp => cl79 opp
  have u37 : ¬ P 197 := fun opp => cl78 opp
  have u38 : ¬ P 196 := fun opp => cl77 opp
  have u39 : ¬ P 195 := fun opp => cl76 opp
  have u40 : ¬ P 42 := fun opp => cl550 opp arg1
  have u41 : ¬ P 38 := fun opp => cl549 opp arg1
  have u42 : ¬ P 46 := fun opp => cl548 opp arg1
  have u43 : ¬ P 19 := fun opp => cl375 opp arg1
  have u44 : ¬ P 4 := fun opp => cl532 opp u43
  have u45 : ¬ P 9 := fun opp => cl387 opp arg1
  have u46 : ¬ P 126 := fun opp => cl245 opp arg1
  have u47 : ¬ P 211 := fun opp => cl206 opp arg0
  have u48 : ¬ P 118 := fun opp => cl255 opp arg0
  have u49 : ¬ P 122 := fun opp => cl352 opp arg0
  have u50 : ¬ P 207 := fun opp => cl353 opp arg0
  have u51 : ¬ P 203 := fun opp => cl418 opp arg0
  have u52 : ¬ P 43 := fun opp => cl539 opp arg0 u46
  have u53 : ¬ P 39 := fun opp => cl545 opp arg0 arg1
  have u54 : P 47 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u41 u53 u5 u4 u40 u52 u3 u2 u42 opp u1 u0
  have u55 : ¬ P 14 := fun opp => cl193 opp u54
  have u56 : ¬ P 127 := fun opp => cl246 u54 opp
  have u57 : P 59 := Classical.byContradiction fun opp => cl514 u54 opp arg1
  have u58 : P 277 := Classical.byContradiction fun opp => cl543 u54 opp arg1
  have u59 : ¬ P 6 := fun opp => cl524 opp u55
  have u60 : ¬ P 119 := fun opp => cl348 u57 opp
  have u61 : ¬ P 204 := fun opp => cl442 opp u58 arg0
  have u62 : P 123 := Classical.byContradiction fun opp => cl11 u27 u26 u25 u24 u23 u22 u21 u20 u48 u60 u19 u18 u49 opp u17 u16 u46 u56 u15 u14
  have u63 : ¬ P 208 := fun opp => cl203 u62 opp
  have u64 : ¬ P 212 := fun opp => cl446 u57 u62 opp
  have u65 : ¬ P 5 := fun opp => cl551 opp u64 u63 u61 u51 u50 u47
  have u66 : P 0 := Classical.byContradiction fun opp => cl522 u59 opp u44 u65 u45
  have u67 : ¬ P 209 := fun opp => cl204 u66 opp
  have u68 : ¬ P 210 := fun opp => cl205 u66 opp
  exact cl16 u39 u38 u37 u36 u35 u34 u33 u32 u51 u61 u31 u30 u50 u63 u67 u68 u47 u64 u29 u28

private theorem rup553 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl172 : Clause172 P)
    (cl171 : Clause171 P)
    (cl168 : Clause168 P)
    (cl167 : Clause167 P)
    (cl83 : Clause83 P)
    (cl82 : Clause82 P)
    (cl81 : Clause81 P)
    (cl80 : Clause80 P)
    (cl79 : Clause79 P)
    (cl78 : Clause78 P)
    (cl77 : Clause77 P)
    (cl76 : Clause76 P)
    (cl277 : Clause277 P)
    (cl223 : Clause223 P)
    (cl203 : Clause203 P)
    (cl341 : Clause341 P)
    (cl202 : Clause202 P)
    (cl201 : Clause201 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl375 : Clause375 P)
    (cl532 : Clause532 P)
    (cl405 : Clause405 P)
    (cl387 : Clause387 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl214 : Clause214 P)
    (cl446 : Clause446 P)
    (cl467 : Clause467 P)
    (cl7 : Clause7 P)
    (cl17 : Clause17 P)
    (cl193 : Clause193 P)
    (cl242 : Clause242 P)
    (cl524 : Clause524 P)
    (cl551 : Clause551 P)
    (cl522 : Clause522 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl16 : Clause16 P) : Clause553 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 234 := fun opp => cl175 opp
  have u15 : ¬ P 233 := fun opp => cl174 opp
  have u16 : ¬ P 230 := fun opp => cl173 opp
  have u17 : ¬ P 229 := fun opp => cl154 opp
  have u18 : ¬ P 226 := fun opp => cl153 opp
  have u19 : ¬ P 225 := fun opp => cl152 opp
  have u20 : ¬ P 220 := fun opp => cl164 opp
  have u21 : ¬ P 222 := fun opp => cl128 opp
  have u22 : ¬ P 221 := fun opp => cl127 opp
  have u23 : ¬ P 219 := fun opp => cl122 opp
  have u24 : ¬ P 218 := fun opp => cl121 opp
  have u25 : ¬ P 217 := fun opp => cl120 opp
  have u26 : ¬ P 216 := fun opp => cl119 opp
  have u27 : ¬ P 215 := fun opp => cl118 opp
  have u28 : ¬ P 214 := fun opp => cl172 opp
  have u29 : ¬ P 213 := fun opp => cl171 opp
  have u30 : ¬ P 206 := fun opp => cl168 opp
  have u31 : ¬ P 205 := fun opp => cl167 opp
  have u32 : ¬ P 202 := fun opp => cl83 opp
  have u33 : ¬ P 201 := fun opp => cl82 opp
  have u34 : ¬ P 200 := fun opp => cl81 opp
  have u35 : ¬ P 199 := fun opp => cl80 opp
  have u36 : ¬ P 198 := fun opp => cl79 opp
  have u37 : ¬ P 197 := fun opp => cl78 opp
  have u38 : ¬ P 196 := fun opp => cl77 opp
  have u39 : ¬ P 195 := fun opp => cl76 opp
  have u40 : ¬ P 228 := fun opp => cl277 arg1 opp
  have u41 : ¬ P 43 := fun opp => cl223 opp arg1
  have u42 : ¬ P 208 := fun opp => cl203 arg1 opp
  have u43 : ¬ P 211 := fun opp => cl341 opp arg2
  have u44 : ¬ P 207 := fun opp => cl202 opp arg2
  have u45 : ¬ P 203 := fun opp => cl201 opp arg2
  have u46 : ¬ P 42 := fun opp => cl550 opp arg3
  have u47 : ¬ P 38 := fun opp => cl549 opp arg3
  have u48 : ¬ P 46 := fun opp => cl548 opp arg3
  have u49 : ¬ P 19 := fun opp => cl375 opp arg3
  have u50 : ¬ P 4 := fun opp => cl532 opp u49
  have u51 : ¬ P 223 := fun opp => cl405 opp arg3
  have u52 : ¬ P 9 := fun opp => cl387 opp arg3
  have u53 : ¬ P 231 := fun opp => cl244 opp arg3
  have u54 : ¬ P 227 := fun opp => cl243 opp arg3
  have u55 : ¬ P 39 := fun opp => cl214 opp arg0
  have u56 : ¬ P 212 := fun opp => cl446 arg0 arg1 opp
  have u57 : ¬ P 232 := fun opp => cl467 arg0 arg1 opp
  have u58 : P 47 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u47 u55 u5 u4 u46 u41 u3 u2 u48 opp u1 u0
  have u59 : P 224 := Classical.byContradiction fun opp => cl17 u27 u26 u25 u24 u23 u20 u22 u21 u51 opp u19 u18 u54 u40 u17 u16 u53 u57 u15 u14
  have u60 : ¬ P 14 := fun opp => cl193 opp u58
  have u61 : ¬ P 204 := fun opp => cl242 opp u59
  have u62 : ¬ P 6 := fun opp => cl524 opp u60
  have u63 : ¬ P 5 := fun opp => cl551 opp u56 u42 u61 u45 u44 u43
  have u64 : P 0 := Classical.byContradiction fun opp => cl522 u62 opp u50 u63 u52
  have u65 : ¬ P 209 := fun opp => cl204 u64 opp
  have u66 : ¬ P 210 := fun opp => cl205 u64 opp
  exact cl16 u39 u38 u37 u36 u35 u34 u33 u32 u45 u61 u31 u30 u44 u42 u65 u66 u43 u56 u29 u28

private theorem rup554 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl375 : Clause375 P)
    (cl532 : Clause532 P)
    (cl406 : Clause406 P)
    (cl405 : Clause405 P)
    (cl387 : Clause387 P)
    (cl359 : Clause359 P)
    (cl244 : Clause244 P)
    (cl243 : Clause243 P)
    (cl235 : Clause235 P)
    (cl223 : Clause223 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl553 : Clause553 P)
    (cl514 : Clause514 P)
    (cl7 : Clause7 P)
    (cl185 : Clause185 P)
    (cl254 : Clause254 P)
    (cl528 : Clause528 P)
    (cl455 : Clause455 P)
    (cl524 : Clause524 P)
    (cl8 : Clause8 P)
    (cl17 : Clause17 P)
    (cl257 : Clause257 P)
    (cl289 : Clause289 P)
    (cl525 : Clause525 P)
    (cl529 : Clause529 P)
    (cl526 : Clause526 P)
    (cl522 : Clause522 P)
    (cl3 : Clause3 P)
    (cl181 : Clause181 P) : Clause554 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 234 := fun opp => cl175 opp
  have u29 : ¬ P 233 := fun opp => cl174 opp
  have u30 : ¬ P 230 := fun opp => cl173 opp
  have u31 : ¬ P 229 := fun opp => cl154 opp
  have u32 : ¬ P 226 := fun opp => cl153 opp
  have u33 : ¬ P 225 := fun opp => cl152 opp
  have u34 : ¬ P 220 := fun opp => cl164 opp
  have u35 : ¬ P 222 := fun opp => cl128 opp
  have u36 : ¬ P 221 := fun opp => cl127 opp
  have u37 : ¬ P 219 := fun opp => cl122 opp
  have u38 : ¬ P 218 := fun opp => cl121 opp
  have u39 : ¬ P 217 := fun opp => cl120 opp
  have u40 : ¬ P 216 := fun opp => cl119 opp
  have u41 : ¬ P 215 := fun opp => cl118 opp
  have u42 : ¬ P 42 := fun opp => cl550 opp arg2
  have u43 : ¬ P 38 := fun opp => cl549 opp arg2
  have u44 : ¬ P 46 := fun opp => cl548 opp arg2
  have u45 : ¬ P 19 := fun opp => cl375 opp arg2
  have u46 : ¬ P 4 := fun opp => cl532 opp u45
  have u47 : ¬ P 62 := fun opp => cl406 opp arg2
  have u48 : ¬ P 223 := fun opp => cl405 opp arg2
  have u49 : ¬ P 9 := fun opp => cl387 opp arg2
  have u50 : ¬ P 66 := fun opp => cl359 opp arg2
  have u51 : ¬ P 231 := fun opp => cl244 opp arg2
  have u52 : ¬ P 227 := fun opp => cl243 opp arg2
  have u53 : ¬ P 58 := fun opp => cl235 opp arg2
  have u54 : ¬ P 43 := fun opp => cl223 opp arg0
  have u55 : ¬ P 143 := fun opp => cl238 arg0 opp
  have u56 : ¬ P 228 := fun opp => cl277 arg0 opp
  have u57 : ¬ P 59 := fun opp => cl553 opp arg0 arg1 arg2
  have u58 : ¬ P 47 := fun opp => cl514 opp u57 arg2
  have u59 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u43 opp u5 u4 u42 u54 u3 u2 u44 u58 u1 u0
  have u60 : ¬ P 14 := fun opp => cl185 opp u59
  have u61 : ¬ P 63 := fun opp => cl254 u59 opp
  have u62 : ¬ P 13 := fun opp => cl528 opp u59 arg2
  have u63 : ¬ P 232 := fun opp => cl455 u59 arg0 opp
  have u64 : ¬ P 6 := fun opp => cl524 opp u60
  have u65 : P 67 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u53 u57 u19 u18 u47 u61 u17 u16 u50 opp u15 u14
  have u66 : P 224 := Classical.byContradiction fun opp => cl17 u41 u40 u39 u38 u37 u34 u36 u35 u48 opp u33 u32 u52 u56 u31 u30 u51 u63 u29 u28
  have u67 : ¬ P 147 := fun opp => cl257 u65 opp
  have u68 : ¬ P 139 := fun opp => cl289 opp u66
  have u69 : ¬ P 11 := fun opp => cl525 opp u68 u55 u67 arg2
  have u70 : ¬ P 5 := fun opp => cl529 opp u62 u69 u59 u45
  have u71 : ¬ P 12 := fun opp => cl526 opp u70 u64 u49
  have u72 : P 0 := Classical.byContradiction fun opp => cl522 u64 opp u46 u70 u49
  have u73 : P 10 := Classical.byContradiction fun opp => cl3 opp u69 u71 u62 u60
  exact cl181 u72 u73

private theorem rup555 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl554 : Clause554 P)
    (cl421 : Clause421 P)
    (cl200 : Clause200 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl245 : Clause245 P)
    (cl514 : Clause514 P)
    (cl513 : Clause513 P)
    (cl11 : Clause11 P)
    (cl256 : Clause256 P)
    (cl408 : Clause408 P)
    (cl7 : Clause7 P) : Clause555 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 49 := fun opp => cl75 opp
  have u15 : ¬ P 48 := fun opp => cl74 opp
  have u16 : ¬ P 45 := fun opp => cl59 opp
  have u17 : ¬ P 44 := fun opp => cl58 opp
  have u18 : ¬ P 41 := fun opp => cl43 opp
  have u19 : ¬ P 40 := fun opp => cl42 opp
  have u20 : ¬ P 37 := fun opp => cl29 opp
  have u21 : ¬ P 36 := fun opp => cl28 opp
  have u22 : ¬ P 35 := fun opp => cl27 opp
  have u23 : ¬ P 34 := fun opp => cl26 opp
  have u24 : ¬ P 33 := fun opp => cl25 opp
  have u25 : ¬ P 32 := fun opp => cl24 opp
  have u26 : ¬ P 31 := fun opp => cl23 opp
  have u27 : ¬ P 30 := fun opp => cl22 opp
  have u28 : ¬ P 123 := fun opp => cl554 opp arg1 arg2
  have u29 : ¬ P 118 := fun opp => cl421 opp arg1
  have u30 : ¬ P 122 := fun opp => cl200 opp arg1
  have u31 : ¬ P 42 := fun opp => cl550 opp arg2
  have u32 : ¬ P 38 := fun opp => cl549 opp arg2
  have u33 : ¬ P 46 := fun opp => cl548 opp arg2
  have u34 : ¬ P 126 := fun opp => cl245 opp arg2
  have u35 : ¬ P 47 := fun opp => cl514 opp arg0 arg2
  have u36 : ¬ P 127 := fun opp => cl513 opp arg0 u32 u31 u33 arg2
  have u37 : P 119 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u29 opp u5 u4 u30 u28 u3 u2 u34 u36 u1 u0
  have u38 : ¬ P 39 := fun opp => cl256 opp u37
  have u39 : ¬ P 43 := fun opp => cl408 opp u37
  exact cl7 u27 u26 u25 u24 u23 u22 u21 u20 u32 u38 u19 u18 u31 u39 u17 u16 u33 u35 u15 u14

private theorem rup556 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl245 : Clause245 P)
    (cl200 : Clause200 P)
    (cl421 : Clause421 P)
    (cl554 : Clause554 P)
    (cl555 : Clause555 P)
    (cl214 : Clause214 P)
    (cl348 : Clause348 P)
    (cl11 : Clause11 P)
    (cl246 : Clause246 P)
    (cl260 : Clause260 P)
    (cl7 : Clause7 P) : Clause556 P := by
  intro arg0 arg1
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 49 := fun opp => cl75 opp
  have u15 : ¬ P 48 := fun opp => cl74 opp
  have u16 : ¬ P 45 := fun opp => cl59 opp
  have u17 : ¬ P 44 := fun opp => cl58 opp
  have u18 : ¬ P 41 := fun opp => cl43 opp
  have u19 : ¬ P 40 := fun opp => cl42 opp
  have u20 : ¬ P 37 := fun opp => cl29 opp
  have u21 : ¬ P 36 := fun opp => cl28 opp
  have u22 : ¬ P 35 := fun opp => cl27 opp
  have u23 : ¬ P 34 := fun opp => cl26 opp
  have u24 : ¬ P 33 := fun opp => cl25 opp
  have u25 : ¬ P 32 := fun opp => cl24 opp
  have u26 : ¬ P 31 := fun opp => cl23 opp
  have u27 : ¬ P 30 := fun opp => cl22 opp
  have u28 : ¬ P 42 := fun opp => cl550 opp arg1
  have u29 : ¬ P 38 := fun opp => cl549 opp arg1
  have u30 : ¬ P 46 := fun opp => cl548 opp arg1
  have u31 : ¬ P 126 := fun opp => cl245 opp arg1
  have u32 : ¬ P 122 := fun opp => cl200 opp arg0
  have u33 : ¬ P 118 := fun opp => cl421 opp arg0
  have u34 : ¬ P 123 := fun opp => cl554 opp arg0 arg1
  have u35 : P 59 := Classical.byContradiction fun opp => cl555 opp arg0 arg1
  have u36 : ¬ P 39 := fun opp => cl214 opp u35
  have u37 : ¬ P 119 := fun opp => cl348 u35 opp
  have u38 : P 127 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u33 u37 u5 u4 u32 u34 u3 u2 u31 opp u1 u0
  have u39 : ¬ P 47 := fun opp => cl246 opp u38
  have u40 : ¬ P 43 := fun opp => cl260 opp u38
  exact cl7 u27 u26 u25 u24 u23 u22 u21 u20 u29 u36 u19 u18 u28 u40 u17 u16 u30 u39 u15 u14

private theorem rup557 (P : Nat → Prop)
    (cl556 : Clause556 P)
    (cl535 : Clause535 P)
    (cl323 : Clause323 P)
    (cl186 : Clause186 P)
    (cl329 : Clause329 P)
    (cl411 : Clause411 P)
    (cl15 : Clause15 P) : Clause557 P := by
  intro arg0 arg1
  have u0 : ¬ P 277 := fun opp => cl556 opp arg1
  have u1 : ¬ P 190 := fun opp => cl535 opp u0 arg1
  have u2 : ¬ P 193 := fun opp => cl323 opp arg1
  have u3 : ¬ P 191 := fun opp => cl186 arg0 opp
  have u4 : ¬ P 194 := fun opp => cl329 arg0 opp
  have u5 : ¬ P 192 := fun opp => cl411 arg0 opp
  exact cl15 u1 u3 u5 u2 u4

private theorem rup558 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl556 : Clause556 P)
    (cl543 : Clause543 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl256 : Clause256 P)
    (cl408 : Clause408 P)
    (cl7 : Clause7 P) : Clause558 P := by
  intro arg0 arg1
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 277 := fun opp => cl556 opp arg1
  have u15 : ¬ P 47 := fun opp => cl543 opp u14 arg1
  have u16 : ¬ P 42 := fun opp => cl550 opp arg1
  have u17 : ¬ P 38 := fun opp => cl549 opp arg1
  have u18 : ¬ P 46 := fun opp => cl548 opp arg1
  have u19 : ¬ P 39 := fun opp => cl256 opp arg0
  have u20 : ¬ P 43 := fun opp => cl408 opp arg0
  exact cl7 u13 u12 u11 u10 u9 u8 u7 u6 u17 u19 u5 u4 u16 u20 u3 u2 u18 u15 u1 u0

private theorem rup559 (P : Nat → Prop)
    (cl556 : Clause556 P)
    (cl535 : Clause535 P)
    (cl323 : Clause323 P)
    (cl190 : Clause190 P)
    (cl270 : Clause270 P)
    (cl415 : Clause415 P)
    (cl15 : Clause15 P) : Clause559 P := by
  intro arg0 arg1
  have u0 : ¬ P 277 := fun opp => cl556 opp arg1
  have u1 : ¬ P 190 := fun opp => cl535 opp u0 arg1
  have u2 : ¬ P 193 := fun opp => cl323 opp arg1
  have u3 : ¬ P 192 := fun opp => cl190 arg0 opp
  have u4 : ¬ P 191 := fun opp => cl270 arg0 opp
  have u5 : ¬ P 194 := fun opp => cl415 arg0 opp
  exact cl15 u1 u4 u3 u2 u5

private theorem rup560 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl556 : Clause556 P)
    (cl543 : Clause543 P)
    (cl550 : Clause550 P)
    (cl549 : Clause549 P)
    (cl548 : Clause548 P)
    (cl260 : Clause260 P)
    (cl513 : Clause513 P)
    (cl7 : Clause7 P)
    (cl214 : Clause214 P) : Clause560 P := by
  intro arg0 arg1
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 41 := fun opp => cl43 opp
  have u5 : ¬ P 40 := fun opp => cl42 opp
  have u6 : ¬ P 37 := fun opp => cl29 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 35 := fun opp => cl27 opp
  have u9 : ¬ P 34 := fun opp => cl26 opp
  have u10 : ¬ P 33 := fun opp => cl25 opp
  have u11 : ¬ P 32 := fun opp => cl24 opp
  have u12 : ¬ P 31 := fun opp => cl23 opp
  have u13 : ¬ P 30 := fun opp => cl22 opp
  have u14 : ¬ P 277 := fun opp => cl556 opp arg1
  have u15 : ¬ P 47 := fun opp => cl543 opp u14 arg1
  have u16 : ¬ P 42 := fun opp => cl550 opp arg1
  have u17 : ¬ P 38 := fun opp => cl549 opp arg1
  have u18 : ¬ P 46 := fun opp => cl548 opp arg1
  have u19 : ¬ P 43 := fun opp => cl260 opp arg0
  have u20 : P 59 := Classical.byContradiction fun opp => cl513 arg0 opp u17 u16 u18 arg1
  have u21 : P 39 := Classical.byContradiction fun opp => cl7 u13 u12 u11 u10 u9 u8 u7 u6 u17 opp u5 u4 u16 u19 u3 u2 u18 u15 u1 u0
  exact cl214 u21 u20

private theorem rup561 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl235 : Clause235 P)
    (cl243 : Clause243 P)
    (cl244 : Clause244 P)
    (cl245 : Clause245 P)
    (cl359 : Clause359 P)
    (cl375 : Clause375 P)
    (cl387 : Clause387 P)
    (cl405 : Clause405 P)
    (cl406 : Clause406 P)
    (cl532 : Clause532 P)
    (cl548 : Clause548 P)
    (cl549 : Clause549 P)
    (cl550 : Clause550 P)
    (cl556 : Clause556 P)
    (cl543 : Clause543 P)
    (cl557 : Clause557 P)
    (cl558 : Clause558 P)
    (cl559 : Clause559 P)
    (cl560 : Clause560 P)
    (cl11 : Clause11 P)
    (cl223 : Clause223 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl7 : Clause7 P)
    (cl185 : Clause185 P)
    (cl214 : Clause214 P)
    (cl254 : Clause254 P)
    (cl528 : Clause528 P)
    (cl455 : Clause455 P)
    (cl524 : Clause524 P)
    (cl8 : Clause8 P)
    (cl17 : Clause17 P)
    (cl257 : Clause257 P)
    (cl289 : Clause289 P)
    (cl525 : Clause525 P)
    (cl529 : Clause529 P)
    (cl526 : Clause526 P)
    (cl522 : Clause522 P)
    (cl3 : Clause3 P)
    (cl181 : Clause181 P) : Clause561 P := by
  intro arg0
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 49 := fun opp => cl75 opp
  have u15 : ¬ P 48 := fun opp => cl74 opp
  have u16 : ¬ P 45 := fun opp => cl59 opp
  have u17 : ¬ P 44 := fun opp => cl58 opp
  have u18 : ¬ P 41 := fun opp => cl43 opp
  have u19 : ¬ P 40 := fun opp => cl42 opp
  have u20 : ¬ P 37 := fun opp => cl29 opp
  have u21 : ¬ P 36 := fun opp => cl28 opp
  have u22 : ¬ P 35 := fun opp => cl27 opp
  have u23 : ¬ P 34 := fun opp => cl26 opp
  have u24 : ¬ P 33 := fun opp => cl25 opp
  have u25 : ¬ P 32 := fun opp => cl24 opp
  have u26 : ¬ P 31 := fun opp => cl23 opp
  have u27 : ¬ P 30 := fun opp => cl22 opp
  have u28 : ¬ P 69 := fun opp => cl97 opp
  have u29 : ¬ P 68 := fun opp => cl96 opp
  have u30 : ¬ P 65 := fun opp => cl90 opp
  have u31 : ¬ P 64 := fun opp => cl89 opp
  have u32 : ¬ P 61 := fun opp => cl166 opp
  have u33 : ¬ P 60 := fun opp => cl165 opp
  have u34 : ¬ P 51 := fun opp => cl163 opp
  have u35 : ¬ P 53 := fun opp => cl126 opp
  have u36 : ¬ P 57 := fun opp => cl88 opp
  have u37 : ¬ P 56 := fun opp => cl87 opp
  have u38 : ¬ P 55 := fun opp => cl86 opp
  have u39 : ¬ P 54 := fun opp => cl85 opp
  have u40 : ¬ P 52 := fun opp => cl125 opp
  have u41 : ¬ P 50 := fun opp => cl84 opp
  have u42 : ¬ P 234 := fun opp => cl175 opp
  have u43 : ¬ P 233 := fun opp => cl174 opp
  have u44 : ¬ P 230 := fun opp => cl173 opp
  have u45 : ¬ P 229 := fun opp => cl154 opp
  have u46 : ¬ P 226 := fun opp => cl153 opp
  have u47 : ¬ P 225 := fun opp => cl152 opp
  have u48 : ¬ P 220 := fun opp => cl164 opp
  have u49 : ¬ P 222 := fun opp => cl128 opp
  have u50 : ¬ P 221 := fun opp => cl127 opp
  have u51 : ¬ P 219 := fun opp => cl122 opp
  have u52 : ¬ P 218 := fun opp => cl121 opp
  have u53 : ¬ P 217 := fun opp => cl120 opp
  have u54 : ¬ P 216 := fun opp => cl119 opp
  have u55 : ¬ P 215 := fun opp => cl118 opp
  have u56 : ¬ P 58 := fun opp => cl235 opp arg0
  have u57 : ¬ P 227 := fun opp => cl243 opp arg0
  have u58 : ¬ P 231 := fun opp => cl244 opp arg0
  have u59 : ¬ P 126 := fun opp => cl245 opp arg0
  have u60 : ¬ P 66 := fun opp => cl359 opp arg0
  have u61 : ¬ P 19 := fun opp => cl375 opp arg0
  have u62 : ¬ P 9 := fun opp => cl387 opp arg0
  have u63 : ¬ P 223 := fun opp => cl405 opp arg0
  have u64 : ¬ P 62 := fun opp => cl406 opp arg0
  have u65 : ¬ P 4 := fun opp => cl532 opp u61
  have u66 : ¬ P 46 := fun opp => cl548 opp arg0
  have u67 : ¬ P 38 := fun opp => cl549 opp arg0
  have u68 : ¬ P 42 := fun opp => cl550 opp arg0
  have u69 : ¬ P 277 := fun opp => cl556 opp arg0
  have u70 : ¬ P 47 := fun opp => cl543 opp u69 arg0
  have u71 : ¬ P 118 := fun opp => cl557 opp arg0
  have u72 : ¬ P 119 := fun opp => cl558 opp arg0
  have u73 : ¬ P 122 := fun opp => cl559 opp arg0
  have u74 : ¬ P 127 := fun opp => cl560 opp arg0
  have u75 : P 123 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u71 u72 u5 u4 u73 opp u3 u2 u59 u74 u1 u0
  have u76 : ¬ P 43 := fun opp => cl223 opp u75
  have u77 : ¬ P 143 := fun opp => cl238 u75 opp
  have u78 : ¬ P 228 := fun opp => cl277 u75 opp
  have u79 : P 39 := Classical.byContradiction fun opp => cl7 u27 u26 u25 u24 u23 u22 u21 u20 u67 opp u19 u18 u68 u76 u17 u16 u66 u70 u15 u14
  have u80 : ¬ P 14 := fun opp => cl185 opp u79
  have u81 : ¬ P 59 := fun opp => cl214 u79 opp
  have u82 : ¬ P 63 := fun opp => cl254 u79 opp
  have u83 : ¬ P 13 := fun opp => cl528 opp u79 arg0
  have u84 : ¬ P 232 := fun opp => cl455 u79 u75 opp
  have u85 : ¬ P 6 := fun opp => cl524 opp u80
  have u86 : P 67 := Classical.byContradiction fun opp => cl8 u41 u34 u40 u35 u39 u38 u37 u36 u56 u81 u33 u32 u64 u82 u31 u30 u60 opp u29 u28
  have u87 : P 224 := Classical.byContradiction fun opp => cl17 u55 u54 u53 u52 u51 u48 u50 u49 u63 opp u47 u46 u57 u78 u45 u44 u58 u84 u43 u42
  have u88 : ¬ P 147 := fun opp => cl257 u86 opp
  have u89 : ¬ P 139 := fun opp => cl289 opp u87
  have u90 : ¬ P 11 := fun opp => cl525 opp u89 u77 u88 arg0
  have u91 : ¬ P 5 := fun opp => cl529 opp u83 u90 u79 u61
  have u92 : ¬ P 12 := fun opp => cl526 opp u91 u85 u62
  have u93 : P 0 := Classical.byContradiction fun opp => cl522 u85 opp u65 u91 u62
  have u94 : P 10 := Classical.byContradiction fun opp => cl3 opp u90 u92 u83 u80
  exact cl181 u93 u94

private theorem rup562 (P : Nat → Prop)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl239 : Clause239 P)
    (cl240 : Clause240 P)
    (cl12 : Clause12 P) : Clause562 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 149 := fun opp => cl124 opp
  have u1 : ¬ P 148 := fun opp => cl123 opp
  have u2 : ¬ P 141 := fun opp => cl117 opp
  have u3 : ¬ P 140 := fun opp => cl116 opp
  have u4 : ¬ P 137 := fun opp => cl115 opp
  have u5 : ¬ P 136 := fun opp => cl114 opp
  have u6 : ¬ P 135 := fun opp => cl113 opp
  have u7 : ¬ P 134 := fun opp => cl112 opp
  have u8 : ¬ P 133 := fun opp => cl111 opp
  have u9 : ¬ P 132 := fun opp => cl110 opp
  have u10 : ¬ P 131 := fun opp => cl109 opp
  have u11 : ¬ P 130 := fun opp => cl108 opp
  have u12 : ¬ P 144 := fun opp => cl239 arg0 opp
  have u13 : ¬ P 145 := fun opp => cl240 arg0 opp
  exact cl12 u11 u10 u9 u8 u7 u6 u5 u4 arg5 arg1 u3 u2 arg3 arg6 u12 u13 arg4 arg2 u1 u0

private theorem rup563 (P : Nat → Prop)
    (cl381 : Clause381 P)
    (cl516 : Clause516 P) : Clause563 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 7 := fun opp => cl381 opp arg0
  exact cl516 arg0 u0 arg2 arg1

private theorem rup564 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl285 : Clause285 P)
    (cl301 : Clause301 P)
    (cl21 : Clause21 P) : Clause564 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 280 := fun opp => cl285 arg0 opp
  have u2 : ¬ P 281 := fun opp => cl301 arg0 opp
  exact cl21 u1 u2 arg1 arg2 u0

private theorem rup565 (P : Nat → Prop)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl105 : Clause105 P)
    (cl179 : Clause179 P)
    (cl104 : Clause104 P)
    (cl103 : Clause103 P)
    (cl170 : Clause170 P)
    (cl151 : Clause151 P)
    (cl102 : Clause102 P)
    (cl101 : Clause101 P)
    (cl100 : Clause100 P)
    (cl99 : Clause99 P)
    (cl150 : Clause150 P)
    (cl98 : Clause98 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl280 : Clause280 P)
    (cl281 : Clause281 P)
    (cl338 : Clause338 P)
    (cl339 : Clause339 P)
    (cl453 : Clause453 P)
    (cl483 : Clause483 P)
    (cl10 : Clause10 P)
    (cl9 : Clause9 P)
    (cl319 : Clause319 P) : Clause565 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 109 := fun opp => cl57 opp
  have u1 : ¬ P 108 := fun opp => cl56 opp
  have u2 : ¬ P 105 := fun opp => cl55 opp
  have u3 : ¬ P 104 := fun opp => cl54 opp
  have u4 : ¬ P 101 := fun opp => cl53 opp
  have u5 : ¬ P 100 := fun opp => cl52 opp
  have u6 : ¬ P 97 := fun opp => cl51 opp
  have u7 : ¬ P 96 := fun opp => cl50 opp
  have u8 : ¬ P 95 := fun opp => cl49 opp
  have u9 : ¬ P 94 := fun opp => cl48 opp
  have u10 : ¬ P 93 := fun opp => cl47 opp
  have u11 : ¬ P 92 := fun opp => cl46 opp
  have u12 : ¬ P 91 := fun opp => cl45 opp
  have u13 : ¬ P 90 := fun opp => cl44 opp
  have u14 : ¬ P 85 := fun opp => cl105 opp
  have u15 : ¬ P 84 := fun opp => cl179 opp
  have u16 : ¬ P 81 := fun opp => cl104 opp
  have u17 : ¬ P 80 := fun opp => cl103 opp
  have u18 : ¬ P 70 := fun opp => cl170 opp
  have u19 : ¬ P 73 := fun opp => cl151 opp
  have u20 : ¬ P 77 := fun opp => cl102 opp
  have u21 : ¬ P 76 := fun opp => cl101 opp
  have u22 : ¬ P 75 := fun opp => cl100 opp
  have u23 : ¬ P 74 := fun opp => cl99 opp
  have u24 : ¬ P 72 := fun opp => cl150 opp
  have u25 : ¬ P 71 := fun opp => cl98 opp
  have u26 : ¬ P 107 := fun opp => cl213 arg5 opp
  have u27 : ¬ P 103 := fun opp => cl211 arg5 opp
  have u28 : ¬ P 98 := fun opp => cl280 opp arg0
  have u29 : ¬ P 102 := fun opp => cl281 opp arg0
  have u30 : ¬ P 78 := fun opp => cl338 opp arg0
  have u31 : ¬ P 82 := fun opp => cl339 opp arg0
  have u32 : ¬ P 106 := fun opp => cl453 arg3 opp arg0
  have u33 : ¬ P 86 := fun opp => cl483 arg3 opp arg0
  have u34 : P 99 := Classical.byContradiction fun opp => cl10 u13 u12 u11 u10 u9 u8 u7 u6 u28 opp u5 u4 u29 u27 u3 u2 u32 u26 u1 u0
  have u35 : P 79 := Classical.byContradiction fun opp => cl9 u18 u25 u24 u19 u23 u22 u21 u20 u30 opp u17 u16 u31 arg4 u15 u14 u33 arg6 arg2 arg1
  exact cl319 u35 u34

private theorem rup566 (P : Nat → Prop)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl105 : Clause105 P)
    (cl179 : Clause179 P)
    (cl104 : Clause104 P)
    (cl103 : Clause103 P)
    (cl170 : Clause170 P)
    (cl151 : Clause151 P)
    (cl102 : Clause102 P)
    (cl101 : Clause101 P)
    (cl100 : Clause100 P)
    (cl99 : Clause99 P)
    (cl150 : Clause150 P)
    (cl98 : Clause98 P)
    (cl336 : Clause336 P)
    (cl331 : Clause331 P)
    (cl279 : Clause279 P)
    (cl364 : Clause364 P)
    (cl362 : Clause362 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl297 : Clause297 P)
    (cl293 : Clause293 P)
    (cl226 : Clause226 P)
    (cl194 : Clause194 P)
    (cl5 : Clause5 P)
    (cl450 : Clause450 P)
    (cl480 : Clause480 P)
    (cl10 : Clause10 P)
    (cl13 : Clause13 P)
    (cl319 : Clause319 P)
    (cl307 : Clause307 P)
    (cl9 : Clause9 P) : Clause566 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8 arg9 arg10 arg11 arg12
  have u0 : ¬ P 109 := fun opp => cl57 opp
  have u1 : ¬ P 108 := fun opp => cl56 opp
  have u2 : ¬ P 105 := fun opp => cl55 opp
  have u3 : ¬ P 104 := fun opp => cl54 opp
  have u4 : ¬ P 101 := fun opp => cl53 opp
  have u5 : ¬ P 100 := fun opp => cl52 opp
  have u6 : ¬ P 97 := fun opp => cl51 opp
  have u7 : ¬ P 96 := fun opp => cl50 opp
  have u8 : ¬ P 95 := fun opp => cl49 opp
  have u9 : ¬ P 94 := fun opp => cl48 opp
  have u10 : ¬ P 93 := fun opp => cl47 opp
  have u11 : ¬ P 92 := fun opp => cl46 opp
  have u12 : ¬ P 91 := fun opp => cl45 opp
  have u13 : ¬ P 90 := fun opp => cl44 opp
  have u14 : ¬ P 169 := fun opp => cl147 opp
  have u15 : ¬ P 168 := fun opp => cl146 opp
  have u16 : ¬ P 161 := fun opp => cl145 opp
  have u17 : ¬ P 160 := fun opp => cl144 opp
  have u18 : ¬ P 155 := fun opp => cl178 opp
  have u19 : ¬ P 153 := fun opp => cl149 opp
  have u20 : ¬ P 157 := fun opp => cl143 opp
  have u21 : ¬ P 156 := fun opp => cl142 opp
  have u22 : ¬ P 152 := fun opp => cl148 opp
  have u23 : ¬ P 154 := fun opp => cl141 opp
  have u24 : ¬ P 151 := fun opp => cl140 opp
  have u25 : ¬ P 150 := fun opp => cl139 opp
  have u26 : ¬ P 85 := fun opp => cl105 opp
  have u27 : ¬ P 84 := fun opp => cl179 opp
  have u28 : ¬ P 81 := fun opp => cl104 opp
  have u29 : ¬ P 80 := fun opp => cl103 opp
  have u30 : ¬ P 70 := fun opp => cl170 opp
  have u31 : ¬ P 73 := fun opp => cl151 opp
  have u32 : ¬ P 77 := fun opp => cl102 opp
  have u33 : ¬ P 76 := fun opp => cl101 opp
  have u34 : ¬ P 75 := fun opp => cl100 opp
  have u35 : ¬ P 74 := fun opp => cl99 opp
  have u36 : ¬ P 72 := fun opp => cl150 opp
  have u37 : ¬ P 71 := fun opp => cl98 opp
  have u38 : ¬ P 78 := fun opp => cl336 opp arg3
  have u39 : ¬ P 158 := fun opp => cl331 opp arg3
  have u40 : ¬ P 98 := fun opp => cl279 opp arg3
  have u41 : ¬ P 24 := fun opp => cl364 opp arg11
  have u42 : ¬ P 23 := fun opp => cl362 opp arg11
  have u43 : ¬ P 107 := fun opp => cl213 arg11 opp
  have u44 : ¬ P 103 := fun opp => cl211 arg11 opp
  have u45 : ¬ P 167 := fun opp => cl297 arg12 opp
  have u46 : ¬ P 163 := fun opp => cl293 arg12 opp
  have u47 : ¬ P 87 := fun opp => cl226 opp arg12
  have u48 : ¬ P 20 := fun opp => cl194 arg0 opp
  have u49 : P 22 := Classical.byContradiction fun opp => cl5 u48 arg9 opp u42 u41
  have u50 : ¬ P 102 := fun opp => cl450 arg0 opp arg3
  have u51 : ¬ P 166 := fun opp => cl480 u49 opp arg3
  have u52 : P 99 := Classical.byContradiction fun opp => cl10 u13 u12 u11 u10 u9 u8 u7 u6 u40 opp u5 u4 u50 u44 u3 u2 arg2 u43 u1 u0
  have u53 : P 162 := Classical.byContradiction fun opp => cl13 u25 u24 u22 u19 u23 u18 u21 u20 u39 arg6 u17 u16 opp u46 arg8 arg7 u51 u45 u15 u14
  have u54 : ¬ P 79 := fun opp => cl319 opp u52
  have u55 : ¬ P 82 := fun opp => cl307 opp u53
  exact cl9 u30 u37 u36 u31 u35 u34 u33 u32 u38 u54 u29 u28 u55 arg10 u27 u26 arg1 u47 arg5 arg4

private theorem rup567 (P : Nat → Prop)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl226 : Clause226 P)
    (cl308 : Clause308 P)
    (cl565 : Clause565 P)
    (cl538 : Clause538 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl195 : Clause195 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl264 : Clause264 P)
    (cl276 : Clause276 P)
    (cl19 : Clause19 P)
    (cl451 : Clause451 P)
    (cl482 : Clause482 P)
    (cl566 : Clause566 P)
    (cl4 : Clause4 P)
    (cl373 : Clause373 P)
    (cl374 : Clause374 P)
    (cl376 : Clause376 P)
    (cl378 : Clause378 P)
    (cl564 : Clause564 P)
    (cl20 : Clause20 P) : Clause567 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8 arg9 arg10 arg11
  have u0 : ¬ P 274 := fun opp => cl177 opp
  have u1 : ¬ P 273 := fun opp => cl176 opp
  have u2 : ¬ P 270 := fun opp => cl158 opp
  have u3 : ¬ P 269 := fun opp => cl157 opp
  have u4 : ¬ P 266 := fun opp => cl156 opp
  have u5 : ¬ P 265 := fun opp => cl155 opp
  have u6 : ¬ P 262 := fun opp => cl138 opp
  have u7 : ¬ P 261 := fun opp => cl137 opp
  have u8 : ¬ P 260 := fun opp => cl136 opp
  have u9 : ¬ P 259 := fun opp => cl135 opp
  have u10 : ¬ P 258 := fun opp => cl134 opp
  have u11 : ¬ P 257 := fun opp => cl133 opp
  have u12 : ¬ P 256 := fun opp => cl132 opp
  have u13 : ¬ P 255 := fun opp => cl131 opp
  have u14 : ¬ P 87 := fun opp => cl226 opp arg11
  have u15 : ¬ P 83 := fun opp => cl308 arg9 opp
  have u16 : ¬ P 267 := fun opp => cl565 opp arg3 arg4 arg7 u15 arg10 u14
  have u17 : ¬ P 18 := fun opp => cl538 opp arg7
  have u18 : ¬ P 165 := fun opp => cl295 arg7 opp
  have u19 : ¬ P 164 := fun opp => cl294 arg7 opp
  have u20 : ¬ P 21 := fun opp => cl195 arg7 opp
  have u21 : ¬ P 272 := fun opp => cl481 arg9 arg11 opp
  have u22 : ¬ P 268 := fun opp => cl484 arg9 arg11 opp
  have u23 : ¬ P 279 := fun opp => cl264 arg0 opp
  have u24 : ¬ P 271 := fun opp => cl276 arg0 opp
  have u25 : P 263 := Classical.byContradiction fun opp => cl19 u13 u12 u11 u10 u9 u8 u7 u6 opp arg5 u5 u4 u16 u22 u3 u2 u24 u21 u1 u0
  have u26 : ¬ P 106 := fun opp => cl451 arg7 opp u25
  have u27 : ¬ P 86 := fun opp => cl482 arg7 opp u25
  have u28 : ¬ P 15 := fun opp => cl566 opp u27 u26 u25 arg3 arg4 arg6 u18 u19 u20 u15 arg10 arg11
  have u29 : P 19 := Classical.byContradiction fun opp => cl4 u28 arg2 arg1 u17 opp
  have u30 : ¬ P 282 := fun opp => cl373 u29 opp
  have u31 : ¬ P 283 := fun opp => cl374 u29 opp
  have u32 : ¬ P 276 := fun opp => cl376 u29 opp
  have u33 : ¬ P 278 := fun opp => cl378 u29 opp
  have u34 : ¬ P 275 := fun opp => cl564 opp u30 u31
  exact cl20 u34 u32 arg8 u33 u23

private theorem rup568 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl214 : Clause214 P)
    (cl328 : Clause328 P)
    (cl327 : Clause327 P)
    (cl254 : Clause254 P)
    (cl414 : Clause414 P)
    (cl8 : Clause8 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl308 : Clause308 P)
    (cl257 : Clause257 P)
    (cl416 : Clause416 P)
    (cl333 : Clause333 P)
    (cl330 : Clause330 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl455 : Clause455 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl226 : Clause226 P)
    (cl526 : Clause526 P)
    (cl563 : Clause563 P)
    (cl3 : Clause3 P)
    (cl195 : Clause195 P)
    (cl294 : Clause294 P)
    (cl295 : Clause295 P)
    (cl382 : Clause382 P)
    (cl495 : Clause495 P)
    (cl538 : Clause538 P)
    (cl562 : Clause562 P)
    (cl2 : Clause2 P)
    (cl289 : Clause289 P)
    (cl332 : Clause332 P)
    (cl452 : Clause452 P)
    (cl227 : Clause227 P)
    (cl228 : Clause228 P)
    (cl368 : Clause368 P)
    (cl369 : Clause369 P)
    (cl565 : Clause565 P)
    (cl567 : Clause567 P)
    (cl17 : Clause17 P)
    (cl265 : Clause265 P)
    (cl282 : Clause282 P)
    (cl19 : Clause19 P)
    (cl451 : Clause451 P)
    (cl482 : Clause482 P)
    (cl566 : Clause566 P)
    (cl4 : Clause4 P)
    (cl373 : Clause373 P)
    (cl374 : Clause374 P)
    (cl376 : Clause376 P)
    (cl378 : Clause378 P)
    (cl564 : Clause564 P)
    (cl20 : Clause20 P) : Clause568 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 64 := fun opp => cl89 opp
  have u11 : ¬ P 65 := fun opp => cl90 opp
  have u12 : ¬ P 68 := fun opp => cl96 opp
  have u13 : ¬ P 69 := fun opp => cl97 opp
  have u14 : ¬ P 234 := fun opp => cl175 opp
  have u15 : ¬ P 233 := fun opp => cl174 opp
  have u16 : ¬ P 230 := fun opp => cl173 opp
  have u17 : ¬ P 229 := fun opp => cl154 opp
  have u18 : ¬ P 226 := fun opp => cl153 opp
  have u19 : ¬ P 225 := fun opp => cl152 opp
  have u20 : ¬ P 220 := fun opp => cl164 opp
  have u21 : ¬ P 222 := fun opp => cl128 opp
  have u22 : ¬ P 221 := fun opp => cl127 opp
  have u23 : ¬ P 219 := fun opp => cl122 opp
  have u24 : ¬ P 218 := fun opp => cl121 opp
  have u25 : ¬ P 217 := fun opp => cl120 opp
  have u26 : ¬ P 216 := fun opp => cl119 opp
  have u27 : ¬ P 215 := fun opp => cl118 opp
  have u28 : ¬ P 274 := fun opp => cl177 opp
  have u29 : ¬ P 273 := fun opp => cl176 opp
  have u30 : ¬ P 270 := fun opp => cl158 opp
  have u31 : ¬ P 269 := fun opp => cl157 opp
  have u32 : ¬ P 266 := fun opp => cl156 opp
  have u33 : ¬ P 265 := fun opp => cl155 opp
  have u34 : ¬ P 262 := fun opp => cl138 opp
  have u35 : ¬ P 261 := fun opp => cl137 opp
  have u36 : ¬ P 260 := fun opp => cl136 opp
  have u37 : ¬ P 259 := fun opp => cl135 opp
  have u38 : ¬ P 258 := fun opp => cl134 opp
  have u39 : ¬ P 257 := fun opp => cl133 opp
  have u40 : ¬ P 256 := fun opp => cl132 opp
  have u41 : ¬ P 255 := fun opp => cl131 opp
  have u42 : ¬ P 59 := fun opp => cl214 arg5 opp
  have u43 : ¬ P 66 := fun opp => cl328 opp arg4
  have u44 : ¬ P 62 := fun opp => cl327 opp arg4
  have u45 : ¬ P 63 := fun opp => cl254 arg5 opp
  have u46 : ¬ P 58 := fun opp => cl414 opp arg4
  have u47 : P 67 := Classical.byContradiction fun opp => cl8 u0 u7 u1 u6 u2 u3 u4 u5 u46 u42 u8 u9 u44 u45 u10 u11 u43 opp u12 u13
  have u48 : ¬ P 272 := fun opp => cl481 u47 arg6 opp
  have u49 : ¬ P 268 := fun opp => cl484 u47 arg6 opp
  have u50 : ¬ P 83 := fun opp => cl308 u47 opp
  have u51 : ¬ P 147 := fun opp => cl257 u47 opp
  have u52 : ¬ P 142 := fun opp => cl416 opp arg4
  have u53 : ¬ P 146 := fun opp => cl333 opp arg4
  have u54 : ¬ P 138 := fun opp => cl330 opp arg4
  have u55 : ¬ P 14 := fun opp => cl185 opp arg5
  have u56 : ¬ P 6 := fun opp => cl524 opp u55
  have u57 : ¬ P 232 := fun opp => cl455 arg5 arg6 opp
  have u58 : ¬ P 228 := fun opp => cl277 arg6 opp
  have u59 : ¬ P 143 := fun opp => cl238 arg6 opp
  have u60 : ¬ P 87 := fun opp => cl226 opp arg6
  have u61 : ¬ P 12 := fun opp => cl526 opp arg2 u56 arg0
  have u62 : ¬ P 13 := fun opp => cl563 opp arg0 arg2
  have u63 : P 11 := Classical.byContradiction fun opp => cl3 arg1 opp u61 u62 u55
  have u64 : ¬ P 21 := fun opp => cl195 u63 opp
  have u65 : ¬ P 164 := fun opp => cl294 u63 opp
  have u66 : ¬ P 165 := fun opp => cl295 u63 opp
  have u67 : ¬ P 8 := fun opp => cl382 opp u63
  have u68 : ¬ P 223 := fun opp => cl495 u63 arg4 opp
  have u69 : ¬ P 18 := fun opp => cl538 opp u63
  have u70 : P 139 := Classical.byContradiction fun opp => cl562 u63 opp u51 u52 u53 u54 u59
  have u71 : P 7 := Classical.byContradiction fun opp => cl2 arg2 u56 opp u67 arg0
  have u72 : ¬ P 224 := fun opp => cl289 u70 opp
  have u73 : ¬ P 159 := fun opp => cl332 u70 opp
  have u74 : ¬ P 264 := fun opp => cl452 arg5 u70 opp
  have u75 : ¬ P 88 := fun opp => cl227 u71 opp
  have u76 : ¬ P 89 := fun opp => cl228 u71 opp
  have u77 : ¬ P 16 := fun opp => cl368 u71 opp
  have u78 : ¬ P 17 := fun opp => cl369 u71 opp
  have u79 : ¬ P 267 := fun opp => cl565 opp u76 u75 u63 u50 arg5 u60
  have u80 : ¬ P 227 := fun opp => cl567 opp u78 u77 u76 u75 u74 u73 u63 arg3 u47 arg5 arg6
  have u81 : P 231 := Classical.byContradiction fun opp => cl17 u27 u26 u25 u24 u23 u20 u22 u21 u68 u72 u19 u18 u80 u58 u17 u16 opp u57 u15 u14
  have u82 : ¬ P 279 := fun opp => cl265 u81 opp
  have u83 : ¬ P 271 := fun opp => cl282 u81 opp
  have u84 : P 263 := Classical.byContradiction fun opp => cl19 u41 u40 u39 u38 u37 u36 u35 u34 opp u74 u33 u32 u79 u49 u31 u30 u83 u48 u29 u28
  have u85 : ¬ P 106 := fun opp => cl451 u63 opp u84
  have u86 : ¬ P 86 := fun opp => cl482 u63 opp u84
  have u87 : ¬ P 15 := fun opp => cl566 opp u86 u85 u84 u76 u75 u73 u66 u65 u64 u50 arg5 arg6
  have u88 : P 19 := Classical.byContradiction fun opp => cl4 u87 u77 u78 u69 opp
  have u89 : ¬ P 282 := fun opp => cl373 u88 opp
  have u90 : ¬ P 283 := fun opp => cl374 u88 opp
  have u91 : ¬ P 276 := fun opp => cl376 u88 opp
  have u92 : ¬ P 278 := fun opp => cl378 u88 opp
  have u93 : ¬ P 275 := fun opp => cl564 opp u89 u90
  exact cl20 u93 u91 arg3 u92 u82

private theorem rup569 (P : Nat → Prop)
    (cl385 : Clause385 P)
    (cl386 : Clause386 P)
    (cl388 : Clause388 P)
    (cl390 : Clause390 P)
    (cl391 : Clause391 P)
    (cl564 : Clause564 P)
    (cl20 : Clause20 P) : Clause569 P := by
  intro arg0 arg1
  have u0 : ¬ P 282 := fun opp => cl385 arg0 opp
  have u1 : ¬ P 283 := fun opp => cl386 arg0 opp
  have u2 : ¬ P 276 := fun opp => cl388 arg0 opp
  have u3 : ¬ P 278 := fun opp => cl390 arg0 opp
  have u4 : ¬ P 279 := fun opp => cl391 arg0 opp
  have u5 : ¬ P 275 := fun opp => cl564 opp u0 u1
  exact cl20 u5 u2 arg1 u3 u4

private theorem rup570 (P : Nat → Prop)
    (cl373 : Clause373 P)
    (cl374 : Clause374 P)
    (cl376 : Clause376 P)
    (cl378 : Clause378 P)
    (cl379 : Clause379 P)
    (cl564 : Clause564 P)
    (cl20 : Clause20 P) : Clause570 P := by
  intro arg0 arg1
  have u0 : ¬ P 282 := fun opp => cl373 arg0 opp
  have u1 : ¬ P 283 := fun opp => cl374 arg0 opp
  have u2 : ¬ P 276 := fun opp => cl376 arg0 opp
  have u3 : ¬ P 278 := fun opp => cl378 arg0 opp
  have u4 : ¬ P 279 := fun opp => cl379 arg0 opp
  have u5 : ¬ P 275 := fun opp => cl564 opp u0 u1
  exact cl20 u5 u2 arg1 u3 u4

private theorem rup571 (P : Nat → Prop)
    (cl570 : Clause570 P)
    (cl532 : Clause532 P)
    (cl569 : Clause569 P)
    (cl181 : Clause181 P)
    (cl395 : Clause395 P)
    (cl522 : Clause522 P) : Clause571 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 19 := fun opp => cl570 opp arg1
  have u1 : ¬ P 4 := fun opp => cl532 opp u0
  have u2 : ¬ P 9 := fun opp => cl569 opp arg1
  have u3 : ¬ P 0 := fun opp => cl181 opp arg0
  have u4 : ¬ P 5 := fun opp => cl395 opp arg0
  exact cl522 arg2 u3 u1 u4 u2

private theorem rup572 (P : Nat → Prop)
    (cl105 : Clause105 P)
    (cl179 : Clause179 P)
    (cl104 : Clause104 P)
    (cl103 : Clause103 P)
    (cl170 : Clause170 P)
    (cl151 : Clause151 P)
    (cl102 : Clause102 P)
    (cl101 : Clause101 P)
    (cl100 : Clause100 P)
    (cl99 : Clause99 P)
    (cl150 : Clause150 P)
    (cl98 : Clause98 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl404 : Clause404 P)
    (cl403 : Clause403 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl279 : Clause279 P)
    (cl336 : Clause336 P)
    (cl496 : Clause496 P)
    (cl491 : Clause491 P)
    (cl9 : Clause9 P)
    (cl10 : Clause10 P)
    (cl319 : Clause319 P) : Clause572 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7
  have u0 : ¬ P 85 := fun opp => cl105 opp
  have u1 : ¬ P 84 := fun opp => cl179 opp
  have u2 : ¬ P 81 := fun opp => cl104 opp
  have u3 : ¬ P 80 := fun opp => cl103 opp
  have u4 : ¬ P 70 := fun opp => cl170 opp
  have u5 : ¬ P 73 := fun opp => cl151 opp
  have u6 : ¬ P 77 := fun opp => cl102 opp
  have u7 : ¬ P 76 := fun opp => cl101 opp
  have u8 : ¬ P 75 := fun opp => cl100 opp
  have u9 : ¬ P 74 := fun opp => cl99 opp
  have u10 : ¬ P 72 := fun opp => cl150 opp
  have u11 : ¬ P 71 := fun opp => cl98 opp
  have u12 : ¬ P 109 := fun opp => cl57 opp
  have u13 : ¬ P 108 := fun opp => cl56 opp
  have u14 : ¬ P 105 := fun opp => cl55 opp
  have u15 : ¬ P 104 := fun opp => cl54 opp
  have u16 : ¬ P 101 := fun opp => cl53 opp
  have u17 : ¬ P 100 := fun opp => cl52 opp
  have u18 : ¬ P 97 := fun opp => cl51 opp
  have u19 : ¬ P 96 := fun opp => cl50 opp
  have u20 : ¬ P 95 := fun opp => cl49 opp
  have u21 : ¬ P 94 := fun opp => cl48 opp
  have u22 : ¬ P 93 := fun opp => cl47 opp
  have u23 : ¬ P 92 := fun opp => cl46 opp
  have u24 : ¬ P 91 := fun opp => cl45 opp
  have u25 : ¬ P 90 := fun opp => cl44 opp
  have u26 : ¬ P 89 := fun opp => cl404 arg3 opp
  have u27 : ¬ P 88 := fun opp => cl403 arg3 opp
  have u28 : ¬ P 107 := fun opp => cl213 arg6 opp
  have u29 : ¬ P 103 := fun opp => cl211 arg6 opp
  have u30 : ¬ P 98 := fun opp => cl279 opp arg0
  have u31 : ¬ P 78 := fun opp => cl336 opp arg0
  have u32 : ¬ P 82 := fun opp => cl496 arg4 opp arg0
  have u33 : ¬ P 102 := fun opp => cl491 arg3 opp arg0
  have u34 : P 79 := Classical.byContradiction fun opp => cl9 u4 u11 u10 u5 u9 u8 u7 u6 u31 opp u3 u2 u32 arg5 u1 u0 arg1 arg7 u27 u26
  have u35 : P 99 := Classical.byContradiction fun opp => cl10 u25 u24 u23 u22 u21 u20 u19 u18 u30 opp u17 u16 u33 u29 u15 u14 arg2 u28 u13 u12
  exact cl319 u34 u35

private theorem rup573 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl276 : Clause276 P)
    (cl282 : Clause282 P)
    (cl17 : Clause17 P) : Clause573 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 227 := fun opp => cl276 opp arg0
  have u15 : ¬ P 231 := fun opp => cl282 opp arg0
  exact cl17 u13 u12 u11 u10 u9 u6 u8 u7 arg2 arg1 u5 u4 u14 arg4 u3 u2 u15 arg3 u1 u0

private theorem rup574 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl569 : Clause569 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl571 : Clause571 P)
    (cl568 : Clause568 P)
    (cl397 : Clause397 P)
    (cl396 : Clause396 P)
    (cl570 : Clause570 P)
    (cl214 : Clause214 P)
    (cl328 : Clause328 P)
    (cl327 : Clause327 P)
    (cl254 : Clause254 P)
    (cl414 : Clause414 P)
    (cl8 : Clause8 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl308 : Clause308 P)
    (cl257 : Clause257 P)
    (cl416 : Clause416 P)
    (cl333 : Clause333 P)
    (cl330 : Clause330 P)
    (cl455 : Clause455 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl226 : Clause226 P)
    (cl495 : Clause495 P)
    (cl538 : Clause538 P)
    (cl562 : Clause562 P)
    (cl4 : Clause4 P)
    (cl289 : Clause289 P)
    (cl403 : Clause403 P)
    (cl404 : Clause404 P)
    (cl565 : Clause565 P)
    (cl573 : Clause573 P)
    (cl19 : Clause19 P)
    (cl482 : Clause482 P)
    (cl572 : Clause572 P)
    (cl451 : Clause451 P) : Clause574 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 64 := fun opp => cl89 opp
  have u11 : ¬ P 65 := fun opp => cl90 opp
  have u12 : ¬ P 68 := fun opp => cl96 opp
  have u13 : ¬ P 69 := fun opp => cl97 opp
  have u14 : ¬ P 274 := fun opp => cl177 opp
  have u15 : ¬ P 273 := fun opp => cl176 opp
  have u16 : ¬ P 270 := fun opp => cl158 opp
  have u17 : ¬ P 269 := fun opp => cl157 opp
  have u18 : ¬ P 266 := fun opp => cl156 opp
  have u19 : ¬ P 265 := fun opp => cl155 opp
  have u20 : ¬ P 262 := fun opp => cl138 opp
  have u21 : ¬ P 261 := fun opp => cl137 opp
  have u22 : ¬ P 260 := fun opp => cl136 opp
  have u23 : ¬ P 259 := fun opp => cl135 opp
  have u24 : ¬ P 258 := fun opp => cl134 opp
  have u25 : ¬ P 257 := fun opp => cl133 opp
  have u26 : ¬ P 256 := fun opp => cl132 opp
  have u27 : ¬ P 255 := fun opp => cl131 opp
  have u28 : ¬ P 9 := fun opp => cl569 opp arg2
  have u29 : ¬ P 14 := fun opp => cl185 opp arg4
  have u30 : ¬ P 6 := fun opp => cl524 opp u29
  have u31 : ¬ P 10 := fun opp => cl571 opp arg2 u30
  have u32 : P 5 := Classical.byContradiction fun opp => cl568 u28 u31 opp arg2 arg3 arg4 arg5
  have u33 : ¬ P 16 := fun opp => cl397 u32 opp
  have u34 : ¬ P 15 := fun opp => cl396 u32 opp
  have u35 : ¬ P 19 := fun opp => cl570 opp arg2
  have u36 : ¬ P 59 := fun opp => cl214 arg4 opp
  have u37 : ¬ P 66 := fun opp => cl328 opp arg3
  have u38 : ¬ P 62 := fun opp => cl327 opp arg3
  have u39 : ¬ P 63 := fun opp => cl254 arg4 opp
  have u40 : ¬ P 58 := fun opp => cl414 opp arg3
  have u41 : P 67 := Classical.byContradiction fun opp => cl8 u0 u7 u1 u6 u2 u3 u4 u5 u40 u36 u8 u9 u38 u39 u10 u11 u37 opp u12 u13
  have u42 : ¬ P 272 := fun opp => cl481 u41 arg5 opp
  have u43 : ¬ P 268 := fun opp => cl484 u41 arg5 opp
  have u44 : ¬ P 83 := fun opp => cl308 u41 opp
  have u45 : ¬ P 147 := fun opp => cl257 u41 opp
  have u46 : ¬ P 142 := fun opp => cl416 opp arg3
  have u47 : ¬ P 146 := fun opp => cl333 opp arg3
  have u48 : ¬ P 138 := fun opp => cl330 opp arg3
  have u49 : ¬ P 232 := fun opp => cl455 arg4 arg5 opp
  have u50 : ¬ P 228 := fun opp => cl277 arg5 opp
  have u51 : ¬ P 143 := fun opp => cl238 arg5 opp
  have u52 : ¬ P 87 := fun opp => cl226 opp arg5
  have u53 : ¬ P 223 := fun opp => cl495 arg0 arg3 opp
  have u54 : ¬ P 18 := fun opp => cl538 opp arg0
  have u55 : P 139 := Classical.byContradiction fun opp => cl562 arg0 opp u45 u46 u47 u48 u51
  have u56 : P 17 := Classical.byContradiction fun opp => cl4 u34 u33 opp u54 u35
  have u57 : ¬ P 224 := fun opp => cl289 u55 opp
  have u58 : ¬ P 88 := fun opp => cl403 u56 opp
  have u59 : ¬ P 89 := fun opp => cl404 u56 opp
  have u60 : ¬ P 267 := fun opp => cl565 opp u59 u58 arg0 u44 arg4 u52
  have u61 : ¬ P 271 := fun opp => cl573 opp u57 u53 u49 u50
  have u62 : P 263 := Classical.byContradiction fun opp => cl19 u27 u26 u25 u24 u23 u22 u21 u20 opp arg1 u19 u18 u60 u43 u17 u16 u61 u42 u15 u14
  have u63 : ¬ P 86 := fun opp => cl482 arg0 opp u62
  have u64 : P 106 := Classical.byContradiction fun opp => cl572 u62 u63 opp u56 u32 u44 arg4 u52
  exact cl451 arg0 u64 u62

private theorem rup575 (P : Nat → Prop)
    (cl426 : Clause426 P)
    (cl432 : Clause432 P)
    (cl1 : Clause1 P) : Clause575 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 2 := fun opp => cl426 opp arg0
  have u1 : ¬ P 3 := fun opp => cl432 opp arg0
  exact cl1 arg2 arg1 u0 u1 arg3

private theorem rup576 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl214 : Clause214 P)
    (cl328 : Clause328 P)
    (cl327 : Clause327 P)
    (cl254 : Clause254 P)
    (cl414 : Clause414 P)
    (cl8 : Clause8 P)
    (cl257 : Clause257 P)
    (cl416 : Clause416 P)
    (cl333 : Clause333 P)
    (cl330 : Clause330 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl238 : Clause238 P)
    (cl569 : Clause569 P)
    (cl570 : Clause570 P)
    (cl532 : Clause532 P)
    (cl571 : Clause571 P)
    (cl568 : Clause568 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl575 : Clause575 P)
    (cl529 : Clause529 P)
    (cl562 : Clause562 P)
    (cl574 : Clause574 P)
    (cl452 : Clause452 P) : Clause576 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 64 := fun opp => cl89 opp
  have u11 : ¬ P 65 := fun opp => cl90 opp
  have u12 : ¬ P 68 := fun opp => cl96 opp
  have u13 : ¬ P 69 := fun opp => cl97 opp
  have u14 : ¬ P 59 := fun opp => cl214 arg2 opp
  have u15 : ¬ P 66 := fun opp => cl328 opp arg1
  have u16 : ¬ P 62 := fun opp => cl327 opp arg1
  have u17 : ¬ P 63 := fun opp => cl254 arg2 opp
  have u18 : ¬ P 58 := fun opp => cl414 opp arg1
  have u19 : P 67 := Classical.byContradiction fun opp => cl8 u0 u7 u1 u6 u2 u3 u4 u5 u18 u14 u8 u9 u16 u17 u10 u11 u15 opp u12 u13
  have u20 : ¬ P 147 := fun opp => cl257 u19 opp
  have u21 : ¬ P 142 := fun opp => cl416 opp arg1
  have u22 : ¬ P 146 := fun opp => cl333 opp arg1
  have u23 : ¬ P 138 := fun opp => cl330 opp arg1
  have u24 : ¬ P 14 := fun opp => cl185 opp arg2
  have u25 : ¬ P 6 := fun opp => cl524 opp u24
  have u26 : ¬ P 143 := fun opp => cl238 arg3 opp
  have u27 : ¬ P 9 := fun opp => cl569 opp arg0
  have u28 : ¬ P 19 := fun opp => cl570 opp arg0
  have u29 : ¬ P 4 := fun opp => cl532 opp u28
  have u30 : ¬ P 10 := fun opp => cl571 opp arg0 u25
  have u31 : P 5 := Classical.byContradiction fun opp => cl568 u27 u30 opp arg0 arg1 arg2 arg3
  have u32 : ¬ P 0 := fun opp => cl180 opp u31
  have u33 : ¬ P 1 := fun opp => cl392 opp u31
  have u34 : ¬ P 13 := fun opp => cl575 opp u33 u32 u29
  have u35 : P 11 := Classical.byContradiction fun opp => cl529 u31 u34 opp arg2 u28
  have u36 : P 139 := Classical.byContradiction fun opp => cl562 u35 opp u20 u21 u22 u23 u26
  have u37 : P 264 := Classical.byContradiction fun opp => cl574 u35 opp arg0 arg1 arg2 arg3
  exact cl452 arg2 u36 u37

private theorem rup577 (P : Nat → Prop)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl538 : Clause538 P)
    (cl396 : Clause396 P)
    (cl397 : Clause397 P)
    (cl4 : Clause4 P)
    (cl403 : Clause403 P)
    (cl404 : Clause404 P)
    (cl565 : Clause565 P)
    (cl19 : Clause19 P)
    (cl451 : Clause451 P)
    (cl482 : Clause482 P)
    (cl572 : Clause572 P) : Clause577 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8 arg9
  have u0 : ¬ P 274 := fun opp => cl177 opp
  have u1 : ¬ P 273 := fun opp => cl176 opp
  have u2 : ¬ P 270 := fun opp => cl158 opp
  have u3 : ¬ P 269 := fun opp => cl157 opp
  have u4 : ¬ P 266 := fun opp => cl156 opp
  have u5 : ¬ P 265 := fun opp => cl155 opp
  have u6 : ¬ P 262 := fun opp => cl138 opp
  have u7 : ¬ P 261 := fun opp => cl137 opp
  have u8 : ¬ P 260 := fun opp => cl136 opp
  have u9 : ¬ P 259 := fun opp => cl135 opp
  have u10 : ¬ P 258 := fun opp => cl134 opp
  have u11 : ¬ P 257 := fun opp => cl133 opp
  have u12 : ¬ P 256 := fun opp => cl132 opp
  have u13 : ¬ P 255 := fun opp => cl131 opp
  have u14 : ¬ P 18 := fun opp => cl538 opp arg3
  have u15 : ¬ P 15 := fun opp => cl396 arg0 opp
  have u16 : ¬ P 16 := fun opp => cl397 arg0 opp
  have u17 : P 17 := Classical.byContradiction fun opp => cl4 u15 u16 opp u14 arg4
  have u18 : ¬ P 88 := fun opp => cl403 u17 opp
  have u19 : ¬ P 89 := fun opp => cl404 u17 opp
  have u20 : ¬ P 267 := fun opp => cl565 opp u19 u18 arg3 arg7 arg8 arg9
  have u21 : P 263 := Classical.byContradiction fun opp => cl19 u13 u12 u11 u10 u9 u8 u7 u6 opp arg2 u5 u4 u20 arg6 u3 u2 arg1 arg5 u1 u0
  have u22 : ¬ P 106 := fun opp => cl451 arg3 opp u21
  have u23 : ¬ P 86 := fun opp => cl482 arg3 opp u21
  exact cl572 u21 u23 u22 u17 arg0 arg7 arg8 arg9

private theorem rup578 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl576 : Clause576 P)
    (cl389 : Clause389 P)
    (cl377 : Clause377 P)
    (cl209 : Clause209 P)
    (cl214 : Clause214 P)
    (cl328 : Clause328 P)
    (cl327 : Clause327 P)
    (cl254 : Clause254 P)
    (cl414 : Clause414 P)
    (cl8 : Clause8 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl308 : Clause308 P)
    (cl257 : Clause257 P)
    (cl416 : Clause416 P)
    (cl333 : Clause333 P)
    (cl330 : Clause330 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl455 : Clause455 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl226 : Clause226 P)
    (cl382 : Clause382 P)
    (cl495 : Clause495 P)
    (cl538 : Clause538 P)
    (cl562 : Clause562 P)
    (cl289 : Clause289 P)
    (cl452 : Clause452 P)
    (cl573 : Clause573 P)
    (cl577 : Clause577 P)
    (cl2 : Clause2 P)
    (cl227 : Clause227 P)
    (cl228 : Clause228 P)
    (cl368 : Clause368 P)
    (cl369 : Clause369 P)
    (cl565 : Clause565 P)
    (cl4 : Clause4 P)
    (cl19 : Clause19 P)
    (cl450 : Clause450 P)
    (cl279 : Clause279 P)
    (cl451 : Clause451 P)
    (cl10 : Clause10 P) : Clause578 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 64 := fun opp => cl89 opp
  have u11 : ¬ P 65 := fun opp => cl90 opp
  have u12 : ¬ P 68 := fun opp => cl96 opp
  have u13 : ¬ P 69 := fun opp => cl97 opp
  have u14 : ¬ P 274 := fun opp => cl177 opp
  have u15 : ¬ P 273 := fun opp => cl176 opp
  have u16 : ¬ P 270 := fun opp => cl158 opp
  have u17 : ¬ P 269 := fun opp => cl157 opp
  have u18 : ¬ P 266 := fun opp => cl156 opp
  have u19 : ¬ P 265 := fun opp => cl155 opp
  have u20 : ¬ P 262 := fun opp => cl138 opp
  have u21 : ¬ P 261 := fun opp => cl137 opp
  have u22 : ¬ P 260 := fun opp => cl136 opp
  have u23 : ¬ P 259 := fun opp => cl135 opp
  have u24 : ¬ P 258 := fun opp => cl134 opp
  have u25 : ¬ P 257 := fun opp => cl133 opp
  have u26 : ¬ P 256 := fun opp => cl132 opp
  have u27 : ¬ P 255 := fun opp => cl131 opp
  have u28 : ¬ P 109 := fun opp => cl57 opp
  have u29 : ¬ P 108 := fun opp => cl56 opp
  have u30 : ¬ P 105 := fun opp => cl55 opp
  have u31 : ¬ P 104 := fun opp => cl54 opp
  have u32 : ¬ P 101 := fun opp => cl53 opp
  have u33 : ¬ P 100 := fun opp => cl52 opp
  have u34 : ¬ P 97 := fun opp => cl51 opp
  have u35 : ¬ P 96 := fun opp => cl50 opp
  have u36 : ¬ P 95 := fun opp => cl49 opp
  have u37 : ¬ P 94 := fun opp => cl48 opp
  have u38 : ¬ P 93 := fun opp => cl47 opp
  have u39 : ¬ P 92 := fun opp => cl46 opp
  have u40 : ¬ P 91 := fun opp => cl45 opp
  have u41 : ¬ P 90 := fun opp => cl44 opp
  have u42 : P 277 := Classical.byContradiction fun opp => cl576 opp arg1 arg2 arg3
  have u43 : ¬ P 9 := fun opp => cl389 opp u42
  have u44 : ¬ P 19 := fun opp => cl377 opp u42
  have u45 : ¬ P 99 := fun opp => cl209 opp u42
  have u46 : ¬ P 59 := fun opp => cl214 arg2 opp
  have u47 : ¬ P 66 := fun opp => cl328 opp arg1
  have u48 : ¬ P 62 := fun opp => cl327 opp arg1
  have u49 : ¬ P 63 := fun opp => cl254 arg2 opp
  have u50 : ¬ P 58 := fun opp => cl414 opp arg1
  have u51 : P 67 := Classical.byContradiction fun opp => cl8 u0 u7 u1 u6 u2 u3 u4 u5 u50 u46 u8 u9 u48 u49 u10 u11 u47 opp u12 u13
  have u52 : ¬ P 272 := fun opp => cl481 u51 arg3 opp
  have u53 : ¬ P 268 := fun opp => cl484 u51 arg3 opp
  have u54 : ¬ P 83 := fun opp => cl308 u51 opp
  have u55 : ¬ P 147 := fun opp => cl257 u51 opp
  have u56 : ¬ P 142 := fun opp => cl416 opp arg1
  have u57 : ¬ P 146 := fun opp => cl333 opp arg1
  have u58 : ¬ P 138 := fun opp => cl330 opp arg1
  have u59 : ¬ P 14 := fun opp => cl185 opp arg2
  have u60 : ¬ P 6 := fun opp => cl524 opp u59
  have u61 : ¬ P 232 := fun opp => cl455 arg2 arg3 opp
  have u62 : ¬ P 107 := fun opp => cl213 arg2 opp
  have u63 : ¬ P 103 := fun opp => cl211 arg2 opp
  have u64 : ¬ P 228 := fun opp => cl277 arg3 opp
  have u65 : ¬ P 143 := fun opp => cl238 arg3 opp
  have u66 : ¬ P 87 := fun opp => cl226 opp arg3
  have u67 : ¬ P 8 := fun opp => cl382 opp arg0
  have u68 : ¬ P 223 := fun opp => cl495 arg0 arg1 opp
  have u69 : ¬ P 18 := fun opp => cl538 opp arg0
  have u70 : P 139 := Classical.byContradiction fun opp => cl562 arg0 opp u55 u56 u57 u58 u65
  have u71 : ¬ P 224 := fun opp => cl289 u70 opp
  have u72 : ¬ P 264 := fun opp => cl452 arg2 u70 opp
  have u73 : ¬ P 271 := fun opp => cl573 opp u71 u68 u61 u64
  have u74 : ¬ P 5 := fun opp => cl577 opp u73 u72 arg0 u44 u52 u53 u54 arg2 u66
  have u75 : P 7 := Classical.byContradiction fun opp => cl2 u74 u60 opp u67 u43
  have u76 : ¬ P 88 := fun opp => cl227 u75 opp
  have u77 : ¬ P 89 := fun opp => cl228 u75 opp
  have u78 : ¬ P 16 := fun opp => cl368 u75 opp
  have u79 : ¬ P 17 := fun opp => cl369 u75 opp
  have u80 : ¬ P 267 := fun opp => cl565 opp u77 u76 arg0 u54 arg2 u66
  have u81 : P 15 := Classical.byContradiction fun opp => cl4 opp u78 u79 u69 u44
  have u82 : P 263 := Classical.byContradiction fun opp => cl19 u27 u26 u25 u24 u23 u22 u21 u20 opp u72 u19 u18 u80 u53 u17 u16 u73 u52 u15 u14
  have u83 : ¬ P 102 := fun opp => cl450 u81 opp u82
  have u84 : ¬ P 98 := fun opp => cl279 opp u82
  have u85 : ¬ P 106 := fun opp => cl451 arg0 opp u82
  exact cl10 u41 u40 u39 u38 u37 u36 u35 u34 u84 u45 u33 u32 u83 u63 u31 u30 u85 u62 u29 u28

private theorem rup579 (P : Nat → Prop)
    (cl524 : Clause524 P)
    (cl526 : Clause526 P)
    (cl563 : Clause563 P)
    (cl522 : Clause522 P)
    (cl3 : Clause3 P)
    (cl181 : Clause181 P) : Clause579 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 6 := fun opp => cl524 opp arg4
  have u1 : ¬ P 12 := fun opp => cl526 opp arg0 u0 arg3
  have u2 : ¬ P 13 := fun opp => cl563 opp arg3 arg0
  have u3 : P 0 := Classical.byContradiction fun opp => cl522 u0 opp arg2 arg0 arg3
  have u4 : P 10 := Classical.byContradiction fun opp => cl3 opp arg1 u1 u2 arg4
  exact cl181 u3 u4

private theorem rup580 (P : Nat → Prop)
    (cl185 : Clause185 P)
    (cl576 : Clause576 P)
    (cl377 : Clause377 P)
    (cl389 : Clause389 P)
    (cl532 : Clause532 P)
    (cl578 : Clause578 P)
    (cl579 : Clause579 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl529 : Clause529 P)
    (cl575 : Clause575 P) : Clause580 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 14 := fun opp => cl185 opp arg1
  have u1 : P 277 := Classical.byContradiction fun opp => cl576 opp arg0 arg1 arg2
  have u2 : ¬ P 19 := fun opp => cl377 opp u1
  have u3 : ¬ P 9 := fun opp => cl389 opp u1
  have u4 : ¬ P 4 := fun opp => cl532 opp u2
  have u5 : ¬ P 11 := fun opp => cl578 opp arg0 arg1 arg2
  have u6 : P 5 := Classical.byContradiction fun opp => cl579 opp u5 u4 u3 u0
  have u7 : ¬ P 0 := fun opp => cl180 opp u6
  have u8 : ¬ P 1 := fun opp => cl392 opp u6
  have u9 : P 13 := Classical.byContradiction fun opp => cl529 u6 opp u5 arg1 u2
  exact cl575 u9 u8 u7 u4

private theorem rup581 (P : Nat → Prop)
    (cl392 : Clause392 P)
    (cl180 : Clause180 P)
    (cl532 : Clause532 P)
    (cl529 : Clause529 P)
    (cl575 : Clause575 P) : Clause581 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 1 := fun opp => cl392 opp arg1
  have u1 : ¬ P 0 := fun opp => cl180 opp arg1
  have u2 : ¬ P 4 := fun opp => cl532 opp arg0
  have u3 : P 13 := Classical.byContradiction fun opp => cl529 arg1 opp arg2 arg3 arg0
  exact cl575 u3 u0 u1 u2

private theorem rup582 (P : Nat → Prop)
    (cl377 : Clause377 P)
    (cl570 : Clause570 P) : Clause582 P := by
  intro arg0
  have u0 : ¬ P 277 := fun opp => cl377 arg0 opp
  exact cl570 arg0 u0

private theorem rup583 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl532 : Clause532 P) : Clause583 P := by
  intro arg0
  have u0 : ¬ P 19 := fun opp => cl582 opp
  exact cl532 arg0 u0

private theorem rup584 (P : Nat → Prop)
    (cl389 : Clause389 P)
    (cl569 : Clause569 P) : Clause584 P := by
  intro arg0
  have u0 : ¬ P 277 := fun opp => cl389 arg0 opp
  exact cl569 arg0 u0

private theorem rup585 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl583 : Clause583 P)
    (cl185 : Clause185 P)
    (cl581 : Clause581 P)
    (cl579 : Clause579 P) : Clause585 P := by
  intro arg0 arg1
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 4 := fun opp => cl583 opp
  have u3 : ¬ P 14 := fun opp => cl185 opp arg1
  have u4 : ¬ P 5 := fun opp => cl581 u0 opp arg0 arg1
  exact cl579 u4 arg0 u2 u1 u3

private theorem rup586 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl585 : Clause585 P)
    (cl195 : Clause195 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl368 : Clause368 P)
    (cl538 : Clause538 P)
    (cl369 : Clause369 P)
    (cl4 : Clause4 P)
    (cl194 : Clause194 P)
    (cl5 : Clause5 P)
    (cl228 : Clause228 P)
    (cl227 : Clause227 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl297 : Clause297 P)
    (cl293 : Clause293 P)
    (cl331 : Clause331 P)
    (cl451 : Clause451 P)
    (cl482 : Clause482 P)
    (cl465 : Clause465 P)
    (cl480 : Clause480 P)
    (cl566 : Clause566 P)
    (cl13 : Clause13 P)
    (cl308 : Clause308 P)
    (cl292 : Clause292 P)
    (cl298 : Clause298 P)
    (cl8 : Clause8 P) : Clause586 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 169 := fun opp => cl147 opp
  have u2 : ¬ P 168 := fun opp => cl146 opp
  have u3 : ¬ P 161 := fun opp => cl145 opp
  have u4 : ¬ P 160 := fun opp => cl144 opp
  have u5 : ¬ P 155 := fun opp => cl178 opp
  have u6 : ¬ P 153 := fun opp => cl149 opp
  have u7 : ¬ P 157 := fun opp => cl143 opp
  have u8 : ¬ P 156 := fun opp => cl142 opp
  have u9 : ¬ P 152 := fun opp => cl148 opp
  have u10 : ¬ P 154 := fun opp => cl141 opp
  have u11 : ¬ P 151 := fun opp => cl140 opp
  have u12 : ¬ P 150 := fun opp => cl139 opp
  have u13 : ¬ P 69 := fun opp => cl97 opp
  have u14 : ¬ P 68 := fun opp => cl96 opp
  have u15 : ¬ P 65 := fun opp => cl90 opp
  have u16 : ¬ P 64 := fun opp => cl89 opp
  have u17 : ¬ P 61 := fun opp => cl166 opp
  have u18 : ¬ P 60 := fun opp => cl165 opp
  have u19 : ¬ P 51 := fun opp => cl163 opp
  have u20 : ¬ P 53 := fun opp => cl126 opp
  have u21 : ¬ P 57 := fun opp => cl88 opp
  have u22 : ¬ P 56 := fun opp => cl87 opp
  have u23 : ¬ P 55 := fun opp => cl86 opp
  have u24 : ¬ P 54 := fun opp => cl85 opp
  have u25 : ¬ P 52 := fun opp => cl125 opp
  have u26 : ¬ P 50 := fun opp => cl84 opp
  have u27 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u28 : ¬ P 21 := fun opp => cl195 u27 opp
  have u29 : ¬ P 23 := fun opp => cl362 opp arg3
  have u30 : ¬ P 24 := fun opp => cl364 opp arg3
  have u31 : ¬ P 16 := fun opp => cl368 arg2 opp
  have u32 : ¬ P 18 := fun opp => cl538 opp u27
  have u33 : ¬ P 17 := fun opp => cl369 arg2 opp
  have u34 : P 15 := Classical.byContradiction fun opp => cl4 opp u31 u33 u32 u0
  have u35 : ¬ P 20 := fun opp => cl194 u34 opp
  have u36 : P 22 := Classical.byContradiction fun opp => cl5 u35 u28 opp u29 u30
  have u37 : ¬ P 89 := fun opp => cl228 arg2 opp
  have u38 : ¬ P 88 := fun opp => cl227 arg2 opp
  have u39 : ¬ P 165 := fun opp => cl295 u27 opp
  have u40 : ¬ P 164 := fun opp => cl294 u27 opp
  have u41 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u42 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u43 : ¬ P 167 := fun opp => cl297 arg4 opp
  have u44 : ¬ P 163 := fun opp => cl293 arg4 opp
  have u45 : ¬ P 158 := fun opp => cl331 opp arg0
  have u46 : ¬ P 106 := fun opp => cl451 u27 opp arg0
  have u47 : ¬ P 86 := fun opp => cl482 u27 opp arg0
  have u48 : ¬ P 66 := fun opp => cl465 u27 opp arg0
  have u49 : ¬ P 166 := fun opp => cl480 u36 opp arg0
  have u50 : P 83 := Classical.byContradiction fun opp => cl566 u34 u47 u46 arg0 u37 u38 arg1 u39 u40 u28 opp arg3 arg4
  have u51 : P 162 := Classical.byContradiction fun opp => cl13 u12 u11 u9 u6 u10 u5 u8 u7 u45 arg1 u4 u3 opp u44 u40 u39 u49 u43 u2 u1
  have u52 : ¬ P 67 := fun opp => cl308 opp u50
  have u53 : ¬ P 58 := fun opp => cl292 opp u51
  have u54 : ¬ P 62 := fun opp => cl298 opp u51
  exact cl8 u26 u19 u25 u20 u24 u23 u22 u21 u53 u42 u18 u17 u54 u41 u16 u15 u48 u52 u14 u13

private theorem rup587 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl247 : Clause247 P)
    (cl198 : Clause198 P)
    (cl197 : Clause197 P)
    (cl196 : Clause196 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl318 : Clause318 P)
    (cl484 : Clause484 P)
    (cl21 : Clause21 P)
    (cl407 : Clause407 P)
    (cl20 : Clause20 P)
    (cl249 : Clause249 P)
    (cl251 : Clause251 P)
    (cl252 : Clause252 P)
    (cl8 : Clause8 P) : Clause587 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 69 := fun opp => cl97 opp
  have u2 : ¬ P 68 := fun opp => cl96 opp
  have u3 : ¬ P 65 := fun opp => cl90 opp
  have u4 : ¬ P 64 := fun opp => cl89 opp
  have u5 : ¬ P 61 := fun opp => cl166 opp
  have u6 : ¬ P 60 := fun opp => cl165 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 53 := fun opp => cl126 opp
  have u9 : ¬ P 57 := fun opp => cl88 opp
  have u10 : ¬ P 56 := fun opp => cl87 opp
  have u11 : ¬ P 55 := fun opp => cl86 opp
  have u12 : ¬ P 54 := fun opp => cl85 opp
  have u13 : ¬ P 52 := fun opp => cl125 opp
  have u14 : ¬ P 50 := fun opp => cl84 opp
  have u15 : ¬ P 281 := fun opp => cl247 arg1 opp
  have u16 : ¬ P 280 := fun opp => cl198 arg1 opp
  have u17 : ¬ P 276 := fun opp => cl197 arg1 opp
  have u18 : ¬ P 275 := fun opp => cl196 arg1 opp
  have u19 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u20 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u21 : ¬ P 283 := fun opp => cl318 arg0 opp
  have u22 : ¬ P 67 := fun opp => cl484 opp arg4 arg0
  have u23 : P 282 := Classical.byContradiction fun opp => cl21 u16 u15 opp u21 u0
  have u24 : ¬ P 278 := fun opp => cl407 opp u23
  have u25 : P 279 := Classical.byContradiction fun opp => cl20 u18 u17 arg2 u24 opp
  have u26 : ¬ P 58 := fun opp => cl249 opp u25
  have u27 : ¬ P 62 := fun opp => cl251 opp u25
  have u28 : ¬ P 66 := fun opp => cl252 opp u25
  exact cl8 u14 u7 u13 u8 u12 u11 u10 u9 u26 u20 u6 u5 u27 u19 u4 u3 u28 u22 u2 u1

private theorem rup588 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl247 : Clause247 P)
    (cl198 : Clause198 P)
    (cl248 : Clause248 P)
    (cl407 : Clause407 P)
    (cl21 : Clause21 P) : Clause588 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 281 := fun opp => cl247 arg1 opp
  have u2 : ¬ P 280 := fun opp => cl198 arg1 opp
  have u3 : ¬ P 283 := fun opp => cl248 arg0 opp
  have u4 : ¬ P 282 := fun opp => cl407 arg0 opp
  exact cl21 u2 u1 u4 u3 u0

private theorem rup589 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl585 : Clause585 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl238 : Clause238 P)
    (cl465 : Clause465 P)
    (cl586 : Clause586 P)
    (cl332 : Clause332 P)
    (cl8 : Clause8 P)
    (cl12 : Clause12 P)
    (cl257 : Clause257 P) : Clause589 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 149 := fun opp => cl124 opp
  have u15 : ¬ P 148 := fun opp => cl123 opp
  have u16 : ¬ P 141 := fun opp => cl117 opp
  have u17 : ¬ P 140 := fun opp => cl116 opp
  have u18 : ¬ P 137 := fun opp => cl115 opp
  have u19 : ¬ P 136 := fun opp => cl114 opp
  have u20 : ¬ P 135 := fun opp => cl113 opp
  have u21 : ¬ P 134 := fun opp => cl112 opp
  have u22 : ¬ P 133 := fun opp => cl111 opp
  have u23 : ¬ P 132 := fun opp => cl110 opp
  have u24 : ¬ P 131 := fun opp => cl109 opp
  have u25 : ¬ P 130 := fun opp => cl108 opp
  have u26 : P 11 := Classical.byContradiction fun opp => cl585 opp arg7
  have u27 : ¬ P 145 := fun opp => cl240 u26 opp
  have u28 : ¬ P 144 := fun opp => cl239 u26 opp
  have u29 : ¬ P 63 := fun opp => cl254 arg7 opp
  have u30 : ¬ P 59 := fun opp => cl214 arg7 opp
  have u31 : ¬ P 143 := fun opp => cl238 arg8 opp
  have u32 : ¬ P 66 := fun opp => cl465 u26 opp arg0
  have u33 : P 159 := Classical.byContradiction fun opp => cl586 arg0 opp arg6 arg7 arg8
  have u34 : ¬ P 139 := fun opp => cl332 opp u33
  have u35 : P 67 := Classical.byContradiction fun opp => cl8 u13 u6 u12 u7 u11 u10 u9 u8 arg5 u30 u5 u4 arg3 u29 u3 u2 u32 opp u1 u0
  have u36 : P 147 := Classical.byContradiction fun opp => cl12 u25 u24 u23 u22 u21 u20 u19 u18 arg2 u34 u17 u16 arg1 u31 u28 u27 arg4 opp u15 u14
  exact cl257 u35 u36

private theorem rup590 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl585 : Clause585 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl455 : Clause455 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl249 : Clause249 P)
    (cl250 : Clause250 P)
    (cl251 : Clause251 P)
    (cl263 : Clause263 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl448 : Clause448 P)
    (cl489 : Clause489 P)
    (cl17 : Clause17 P)
    (cl252 : Clause252 P)
    (cl289 : Clause289 P)
    (cl8 : Clause8 P)
    (cl12 : Clause12 P)
    (cl257 : Clause257 P) : Clause590 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 69 := fun opp => cl97 opp
  have u15 : ¬ P 68 := fun opp => cl96 opp
  have u16 : ¬ P 65 := fun opp => cl90 opp
  have u17 : ¬ P 64 := fun opp => cl89 opp
  have u18 : ¬ P 61 := fun opp => cl166 opp
  have u19 : ¬ P 60 := fun opp => cl165 opp
  have u20 : ¬ P 51 := fun opp => cl163 opp
  have u21 : ¬ P 53 := fun opp => cl126 opp
  have u22 : ¬ P 57 := fun opp => cl88 opp
  have u23 : ¬ P 56 := fun opp => cl87 opp
  have u24 : ¬ P 55 := fun opp => cl86 opp
  have u25 : ¬ P 54 := fun opp => cl85 opp
  have u26 : ¬ P 52 := fun opp => cl125 opp
  have u27 : ¬ P 50 := fun opp => cl84 opp
  have u28 : ¬ P 149 := fun opp => cl124 opp
  have u29 : ¬ P 148 := fun opp => cl123 opp
  have u30 : ¬ P 141 := fun opp => cl117 opp
  have u31 : ¬ P 140 := fun opp => cl116 opp
  have u32 : ¬ P 137 := fun opp => cl115 opp
  have u33 : ¬ P 136 := fun opp => cl114 opp
  have u34 : ¬ P 135 := fun opp => cl113 opp
  have u35 : ¬ P 134 := fun opp => cl112 opp
  have u36 : ¬ P 133 := fun opp => cl111 opp
  have u37 : ¬ P 132 := fun opp => cl110 opp
  have u38 : ¬ P 131 := fun opp => cl109 opp
  have u39 : ¬ P 130 := fun opp => cl108 opp
  have u40 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u41 : ¬ P 145 := fun opp => cl240 u40 opp
  have u42 : ¬ P 144 := fun opp => cl239 u40 opp
  have u43 : ¬ P 232 := fun opp => cl455 arg2 arg3 opp
  have u44 : ¬ P 63 := fun opp => cl254 arg2 opp
  have u45 : ¬ P 59 := fun opp => cl214 arg2 opp
  have u46 : ¬ P 228 := fun opp => cl277 arg3 opp
  have u47 : ¬ P 143 := fun opp => cl238 arg3 opp
  have u48 : ¬ P 58 := fun opp => cl249 opp arg0
  have u49 : ¬ P 146 := fun opp => cl250 opp arg0
  have u50 : ¬ P 62 := fun opp => cl251 opp arg0
  have u51 : ¬ P 223 := fun opp => cl263 opp arg0
  have u52 : ¬ P 227 := fun opp => cl264 opp arg0
  have u53 : ¬ P 231 := fun opp => cl265 opp arg0
  have u54 : ¬ P 138 := fun opp => cl448 arg1 opp arg0
  have u55 : ¬ P 142 := fun opp => cl489 arg2 opp arg0
  have u56 : P 224 := Classical.byContradiction fun opp => cl17 u13 u12 u11 u10 u9 u6 u8 u7 u51 opp u5 u4 u52 u46 u3 u2 u53 u43 u1 u0
  have u57 : ¬ P 66 := fun opp => cl252 opp arg0
  have u58 : ¬ P 139 := fun opp => cl289 opp u56
  have u59 : P 67 := Classical.byContradiction fun opp => cl8 u27 u20 u26 u21 u25 u24 u23 u22 u48 u45 u19 u18 u50 u44 u17 u16 u57 opp u15 u14
  have u60 : P 147 := Classical.byContradiction fun opp => cl12 u39 u38 u37 u36 u35 u34 u33 u32 u54 u58 u31 u30 u55 u47 u42 u41 u49 opp u29 u28
  exact cl257 u59 u60

private theorem rup591 (P : Nat → Prop)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl221 : Clause221 P)
    (cl220 : Clause220 P)
    (cl585 : Clause585 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl354 : Clause354 P)
    (cl297 : Clause297 P)
    (cl293 : Clause293 P)
    (cl219 : Clause219 P)
    (cl468 : Clause468 P)
    (cl500 : Clause500 P)
    (cl18 : Clause18 P)
    (cl305 : Clause305 P)
    (cl315 : Clause315 P)
    (cl13 : Clause13 P) : Clause591 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 250 := fun opp => cl162 opp
  have u1 : ¬ P 249 := fun opp => cl161 opp
  have u2 : ¬ P 246 := fun opp => cl160 opp
  have u3 : ¬ P 245 := fun opp => cl159 opp
  have u4 : ¬ P 239 := fun opp => cl169 opp
  have u5 : ¬ P 242 := fun opp => cl130 opp
  have u6 : ¬ P 241 := fun opp => cl129 opp
  have u7 : ¬ P 240 := fun opp => cl95 opp
  have u8 : ¬ P 238 := fun opp => cl94 opp
  have u9 : ¬ P 237 := fun opp => cl93 opp
  have u10 : ¬ P 236 := fun opp => cl92 opp
  have u11 : ¬ P 235 := fun opp => cl91 opp
  have u12 : ¬ P 169 := fun opp => cl147 opp
  have u13 : ¬ P 168 := fun opp => cl146 opp
  have u14 : ¬ P 161 := fun opp => cl145 opp
  have u15 : ¬ P 160 := fun opp => cl144 opp
  have u16 : ¬ P 155 := fun opp => cl178 opp
  have u17 : ¬ P 153 := fun opp => cl149 opp
  have u18 : ¬ P 157 := fun opp => cl143 opp
  have u19 : ¬ P 156 := fun opp => cl142 opp
  have u20 : ¬ P 152 := fun opp => cl148 opp
  have u21 : ¬ P 154 := fun opp => cl141 opp
  have u22 : ¬ P 151 := fun opp => cl140 opp
  have u23 : ¬ P 150 := fun opp => cl139 opp
  have u24 : ¬ P 254 := fun opp => cl221 arg4 opp
  have u25 : ¬ P 253 := fun opp => cl220 arg4 opp
  have u26 : P 11 := Classical.byContradiction fun opp => cl585 opp arg5
  have u27 : ¬ P 165 := fun opp => cl295 u26 opp
  have u28 : ¬ P 164 := fun opp => cl294 u26 opp
  have u29 : ¬ P 248 := fun opp => cl354 arg6 opp
  have u30 : ¬ P 167 := fun opp => cl297 arg6 opp
  have u31 : ¬ P 163 := fun opp => cl293 arg6 opp
  have u32 : ¬ P 252 := fun opp => cl219 arg6 opp
  have u33 : ¬ P 159 := fun opp => cl468 arg6 opp arg0
  have u34 : ¬ P 244 := fun opp => cl500 arg5 arg6 opp arg0
  have u35 : P 251 := Classical.byContradiction fun opp => cl18 u11 u10 u9 u8 u4 u7 u6 u5 arg2 u34 u3 u2 arg1 u29 u1 u0 opp u32 u25 u24
  have u36 : ¬ P 158 := fun opp => cl305 opp u35
  have u37 : ¬ P 166 := fun opp => cl315 opp u35
  exact cl13 u23 u22 u20 u17 u21 u16 u19 u18 u36 u33 u15 u14 arg3 u31 u28 u27 u37 u30 u13 u12

private theorem rup592 (P : Nat → Prop)
    (cl471 : Clause471 P)
    (cl588 : Clause588 P)
    (cl15 : Clause15 P) : Clause592 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 192 := fun opp => cl471 arg4 opp arg0
  have u1 : ¬ P 190 := fun opp => cl588 arg0 opp
  exact cl15 u1 arg2 u0 arg1 arg3

private theorem rup593 (P : Nat → Prop)
    (cl197 : Clause197 P)
    (cl316 : Clause316 P)
    (cl15 : Clause15 P) : Clause593 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 190 := fun opp => cl197 opp arg0
  have u1 : ¬ P 192 := fun opp => cl316 opp arg0
  exact cl15 u0 arg2 u1 arg1 arg3

private theorem rup594 (P : Nat → Prop)
    (cl309 : Clause309 P)
    (cl344 : Clause344 P)
    (cl497 : Clause497 P)
    (cl591 : Clause591 P) : Clause594 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 162 := fun opp => cl309 arg0 opp
  have u1 : ¬ P 243 := fun opp => cl344 arg0 opp
  have u2 : ¬ P 247 := fun opp => cl497 arg1 arg0 opp
  exact cl591 arg2 u2 u1 u0 arg3 arg4 arg5

private theorem rup595 (P : Nat → Prop)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl286 : Clause286 P)
    (cl287 : Clause287 P)
    (cl288 : Clause288 P)
    (cl10 : Clause10 P) : Clause595 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 109 := fun opp => cl57 opp
  have u1 : ¬ P 108 := fun opp => cl56 opp
  have u2 : ¬ P 105 := fun opp => cl55 opp
  have u3 : ¬ P 104 := fun opp => cl54 opp
  have u4 : ¬ P 101 := fun opp => cl53 opp
  have u5 : ¬ P 100 := fun opp => cl52 opp
  have u6 : ¬ P 97 := fun opp => cl51 opp
  have u7 : ¬ P 96 := fun opp => cl50 opp
  have u8 : ¬ P 95 := fun opp => cl49 opp
  have u9 : ¬ P 94 := fun opp => cl48 opp
  have u10 : ¬ P 93 := fun opp => cl47 opp
  have u11 : ¬ P 92 := fun opp => cl46 opp
  have u12 : ¬ P 91 := fun opp => cl45 opp
  have u13 : ¬ P 90 := fun opp => cl44 opp
  have u14 : ¬ P 107 := fun opp => cl213 arg2 opp
  have u15 : ¬ P 103 := fun opp => cl211 arg2 opp
  have u16 : ¬ P 98 := fun opp => cl286 opp arg0
  have u17 : ¬ P 102 := fun opp => cl287 opp arg0
  have u18 : ¬ P 106 := fun opp => cl288 opp arg0
  exact cl10 u13 u12 u11 u10 u9 u8 u7 u6 u16 arg1 u5 u4 u17 u15 u3 u2 u18 u14 u1 u0

private theorem rup596 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl221 : Clause221 P)
    (cl220 : Clause220 P)
    (cl354 : Clause354 P)
    (cl277 : Clause277 P)
    (cl219 : Clause219 P)
    (cl283 : Clause283 P)
    (cl409 : Clause409 P)
    (cl419 : Clause419 P)
    (cl17 : Clause17 P)
    (cl271 : Clause271 P)
    (cl273 : Clause273 P)
    (cl18 : Clause18 P) : Clause596 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 250 := fun opp => cl162 opp
  have u15 : ¬ P 249 := fun opp => cl161 opp
  have u16 : ¬ P 246 := fun opp => cl160 opp
  have u17 : ¬ P 245 := fun opp => cl159 opp
  have u18 : ¬ P 239 := fun opp => cl169 opp
  have u19 : ¬ P 242 := fun opp => cl130 opp
  have u20 : ¬ P 241 := fun opp => cl129 opp
  have u21 : ¬ P 240 := fun opp => cl95 opp
  have u22 : ¬ P 238 := fun opp => cl94 opp
  have u23 : ¬ P 237 := fun opp => cl93 opp
  have u24 : ¬ P 236 := fun opp => cl92 opp
  have u25 : ¬ P 235 := fun opp => cl91 opp
  have u26 : ¬ P 254 := fun opp => cl221 arg3 opp
  have u27 : ¬ P 253 := fun opp => cl220 arg3 opp
  have u28 : ¬ P 248 := fun opp => cl354 arg5 opp
  have u29 : ¬ P 228 := fun opp => cl277 arg5 opp
  have u30 : ¬ P 252 := fun opp => cl219 arg5 opp
  have u31 : ¬ P 231 := fun opp => cl283 arg0 opp
  have u32 : ¬ P 227 := fun opp => cl409 arg0 opp
  have u33 : ¬ P 247 := fun opp => cl419 arg0 opp
  have u34 : P 223 := Classical.byContradiction fun opp => cl17 u13 u12 u11 u10 u9 u6 u8 u7 opp arg1 u5 u4 u32 u29 u3 u2 u31 arg4 u1 u0
  have u35 : ¬ P 243 := fun opp => cl271 u34 opp
  have u36 : ¬ P 251 := fun opp => cl273 u34 opp
  exact cl18 u25 u24 u23 u22 u18 u21 u20 u19 u35 arg2 u17 u16 u33 u28 u15 u14 u36 u30 u27 u26

private theorem rup597 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl273 : Clause273 P)
    (cl314 : Clause314 P)
    (cl17 : Clause17 P) : Clause597 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 223 := fun opp => cl273 opp arg0
  have u15 : ¬ P 227 := fun opp => cl314 opp arg0
  exact cl17 u13 u12 u11 u10 u9 u6 u8 u7 u14 arg2 u5 u4 u15 arg4 u3 u2 arg1 arg3 u1 u0

private theorem rup598 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl118 : Clause118 P)
    (cl119 : Clause119 P)
    (cl120 : Clause120 P)
    (cl121 : Clause121 P)
    (cl122 : Clause122 P)
    (cl127 : Clause127 P)
    (cl128 : Clause128 P)
    (cl164 : Clause164 P)
    (cl152 : Clause152 P)
    (cl153 : Clause153 P)
    (cl131 : Clause131 P)
    (cl132 : Clause132 P)
    (cl133 : Clause133 P)
    (cl134 : Clause134 P)
    (cl135 : Clause135 P)
    (cl136 : Clause136 P)
    (cl137 : Clause137 P)
    (cl138 : Clause138 P)
    (cl155 : Clause155 P)
    (cl156 : Clause156 P)
    (cl157 : Clause157 P)
    (cl158 : Clause158 P)
    (cl176 : Clause176 P)
    (cl177 : Clause177 P)
    (cl76 : Clause76 P)
    (cl77 : Clause77 P)
    (cl78 : Clause78 P)
    (cl79 : Clause79 P)
    (cl80 : Clause80 P)
    (cl81 : Clause81 P)
    (cl82 : Clause82 P)
    (cl83 : Clause83 P)
    (cl167 : Clause167 P)
    (cl168 : Clause168 P)
    (cl583 : Clause583 P)
    (cl561 : Clause561 P)
    (cl171 : Clause171 P)
    (cl172 : Clause172 P)
    (cl154 : Clause154 P)
    (cl173 : Clause173 P)
    (cl174 : Clause174 P)
    (cl175 : Clause175 P)
    (cl98 : Clause98 P)
    (cl150 : Clause150 P)
    (cl99 : Clause99 P)
    (cl100 : Clause100 P)
    (cl101 : Clause101 P)
    (cl102 : Clause102 P)
    (cl151 : Clause151 P)
    (cl170 : Clause170 P)
    (cl103 : Clause103 P)
    (cl104 : Clause104 P)
    (cl139 : Clause139 P)
    (cl140 : Clause140 P)
    (cl141 : Clause141 P)
    (cl148 : Clause148 P)
    (cl142 : Clause142 P)
    (cl143 : Clause143 P)
    (cl149 : Clause149 P)
    (cl178 : Clause178 P)
    (cl144 : Clause144 P)
    (cl145 : Clause145 P)
    (cl146 : Clause146 P)
    (cl147 : Clause147 P)
    (cl179 : Clause179 P)
    (cl105 : Clause105 P)
    (cl584 : Clause584 P)
    (cl73 : Clause73 P)
    (cl72 : Clause72 P)
    (cl71 : Clause71 P)
    (cl70 : Clause70 P)
    (cl69 : Clause69 P)
    (cl68 : Clause68 P)
    (cl67 : Clause67 P)
    (cl66 : Clause66 P)
    (cl65 : Clause65 P)
    (cl64 : Clause64 P)
    (cl63 : Clause63 P)
    (cl62 : Clause62 P)
    (cl61 : Clause61 P)
    (cl60 : Clause60 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl2 : Clause2 P)
    (cl228 : Clause228 P)
    (cl227 : Clause227 P)
    (cl226 : Clause226 P)
    (cl469 : Clause469 P)
    (cl308 : Clause308 P)
    (cl297 : Clause297 P)
    (cl347 : Clause347 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl293 : Clause293 P)
    (cl468 : Clause468 P)
    (cl303 : Clause303 P)
    (cl13 : Clause13 P)
    (cl306 : Clause306 P)
    (cl307 : Clause307 P)
    (cl9 : Clause9 P)
    (cl346 : Clause346 P)
    (cl455 : Clause455 P)
    (cl284 : Clause284 P)
    (cl277 : Clause277 P)
    (cl301 : Clause301 P)
    (cl285 : Clause285 P)
    (cl302 : Clause302 P)
    (cl21 : Clause21 P)
    (cl418 : Clause418 P)
    (cl206 : Clause206 P)
    (cl353 : Clause353 P)
    (cl203 : Clause203 P)
    (cl522 : Clause522 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl481 : Clause481 P)
    (cl565 : Clause565 P)
    (cl484 : Clause484 P)
    (cl586 : Clause586 P)
    (cl470 : Clause470 P)
    (cl595 : Clause595 P)
    (cl19 : Clause19 P)
    (cl472 : Clause472 P)
    (cl16 : Clause16 P)
    (cl242 : Clause242 P)
    (cl271 : Clause271 P)
    (cl17 : Clause17 P)
    (cl367 : Clause367 P)
    (cl311 : Clause311 P)
    (cl312 : Clause312 P)
    (cl195 : Clause195 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl368 : Clause368 P)
    (cl538 : Clause538 P)
    (cl369 : Clause369 P)
    (cl4 : Clause4 P)
    (cl194 : Clause194 P)
    (cl5 : Clause5 P)
    (cl343 : Clause343 P)
    (cl342 : Clause342 P)
    (cl310 : Clause310 P)
    (cl14 : Clause14 P)
    (cl502 : Clause502 P)
    (cl508 : Clause508 P)
    (cl505 : Clause505 P)
    (cl6 : Clause6 P) : Clause598 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 215 := fun opp => cl118 opp
  have u2 : ¬ P 216 := fun opp => cl119 opp
  have u3 : ¬ P 217 := fun opp => cl120 opp
  have u4 : ¬ P 218 := fun opp => cl121 opp
  have u5 : ¬ P 219 := fun opp => cl122 opp
  have u6 : ¬ P 221 := fun opp => cl127 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 220 := fun opp => cl164 opp
  have u9 : ¬ P 225 := fun opp => cl152 opp
  have u10 : ¬ P 226 := fun opp => cl153 opp
  have u11 : ¬ P 255 := fun opp => cl131 opp
  have u12 : ¬ P 256 := fun opp => cl132 opp
  have u13 : ¬ P 257 := fun opp => cl133 opp
  have u14 : ¬ P 258 := fun opp => cl134 opp
  have u15 : ¬ P 259 := fun opp => cl135 opp
  have u16 : ¬ P 260 := fun opp => cl136 opp
  have u17 : ¬ P 261 := fun opp => cl137 opp
  have u18 : ¬ P 262 := fun opp => cl138 opp
  have u19 : ¬ P 265 := fun opp => cl155 opp
  have u20 : ¬ P 266 := fun opp => cl156 opp
  have u21 : ¬ P 269 := fun opp => cl157 opp
  have u22 : ¬ P 270 := fun opp => cl158 opp
  have u23 : ¬ P 273 := fun opp => cl176 opp
  have u24 : ¬ P 274 := fun opp => cl177 opp
  have u25 : ¬ P 195 := fun opp => cl76 opp
  have u26 : ¬ P 196 := fun opp => cl77 opp
  have u27 : ¬ P 197 := fun opp => cl78 opp
  have u28 : ¬ P 198 := fun opp => cl79 opp
  have u29 : ¬ P 199 := fun opp => cl80 opp
  have u30 : ¬ P 200 := fun opp => cl81 opp
  have u31 : ¬ P 201 := fun opp => cl82 opp
  have u32 : ¬ P 202 := fun opp => cl83 opp
  have u33 : ¬ P 205 := fun opp => cl167 opp
  have u34 : ¬ P 206 := fun opp => cl168 opp
  have u35 : ¬ P 4 := fun opp => cl583 opp
  have u36 : ¬ P 284 := fun opp => cl561 opp
  have u37 : ¬ P 213 := fun opp => cl171 opp
  have u38 : ¬ P 214 := fun opp => cl172 opp
  have u39 : ¬ P 229 := fun opp => cl154 opp
  have u40 : ¬ P 230 := fun opp => cl173 opp
  have u41 : ¬ P 233 := fun opp => cl174 opp
  have u42 : ¬ P 234 := fun opp => cl175 opp
  have u43 : ¬ P 71 := fun opp => cl98 opp
  have u44 : ¬ P 72 := fun opp => cl150 opp
  have u45 : ¬ P 74 := fun opp => cl99 opp
  have u46 : ¬ P 75 := fun opp => cl100 opp
  have u47 : ¬ P 76 := fun opp => cl101 opp
  have u48 : ¬ P 77 := fun opp => cl102 opp
  have u49 : ¬ P 73 := fun opp => cl151 opp
  have u50 : ¬ P 70 := fun opp => cl170 opp
  have u51 : ¬ P 80 := fun opp => cl103 opp
  have u52 : ¬ P 81 := fun opp => cl104 opp
  have u53 : ¬ P 150 := fun opp => cl139 opp
  have u54 : ¬ P 151 := fun opp => cl140 opp
  have u55 : ¬ P 154 := fun opp => cl141 opp
  have u56 : ¬ P 152 := fun opp => cl148 opp
  have u57 : ¬ P 156 := fun opp => cl142 opp
  have u58 : ¬ P 157 := fun opp => cl143 opp
  have u59 : ¬ P 153 := fun opp => cl149 opp
  have u60 : ¬ P 155 := fun opp => cl178 opp
  have u61 : ¬ P 160 := fun opp => cl144 opp
  have u62 : ¬ P 161 := fun opp => cl145 opp
  have u63 : ¬ P 168 := fun opp => cl146 opp
  have u64 : ¬ P 169 := fun opp => cl147 opp
  have u65 : ¬ P 84 := fun opp => cl179 opp
  have u66 : ¬ P 85 := fun opp => cl105 opp
  have u67 : ¬ P 9 := fun opp => cl584 opp
  have u68 : ¬ P 189 := fun opp => cl73 opp
  have u69 : ¬ P 188 := fun opp => cl72 opp
  have u70 : ¬ P 185 := fun opp => cl71 opp
  have u71 : ¬ P 184 := fun opp => cl70 opp
  have u72 : ¬ P 181 := fun opp => cl69 opp
  have u73 : ¬ P 180 := fun opp => cl68 opp
  have u74 : ¬ P 177 := fun opp => cl67 opp
  have u75 : ¬ P 176 := fun opp => cl66 opp
  have u76 : ¬ P 175 := fun opp => cl65 opp
  have u77 : ¬ P 174 := fun opp => cl64 opp
  have u78 : ¬ P 173 := fun opp => cl63 opp
  have u79 : ¬ P 172 := fun opp => cl62 opp
  have u80 : ¬ P 171 := fun opp => cl61 opp
  have u81 : ¬ P 170 := fun opp => cl60 opp
  have u82 : ¬ P 14 := fun opp => cl185 opp arg7
  have u83 : ¬ P 6 := fun opp => cl524 opp u82
  have u84 : P 11 := Classical.byContradiction fun opp => cl585 opp arg7
  have u85 : ¬ P 8 := fun opp => cl382 opp u84
  have u86 : P 7 := Classical.byContradiction fun opp => cl2 arg6 u83 opp u85 u67
  have u87 : ¬ P 89 := fun opp => cl228 u86 opp
  have u88 : ¬ P 88 := fun opp => cl227 u86 opp
  have u89 : ¬ P 87 := fun opp => cl226 opp arg8
  have u90 : ¬ P 79 := fun opp => cl469 arg3 opp arg5
  have u91 : ¬ P 83 := fun opp => cl308 arg3 opp
  have u92 : ¬ P 167 := fun opp => cl297 arg8 opp
  have u93 : ¬ P 166 := fun opp => cl347 arg2 opp
  have u94 : ¬ P 165 := fun opp => cl295 u84 opp
  have u95 : ¬ P 164 := fun opp => cl294 u84 opp
  have u96 : ¬ P 163 := fun opp => cl293 arg8 opp
  have u97 : ¬ P 159 := fun opp => cl468 arg8 opp arg5
  have u98 : ¬ P 158 := fun opp => cl303 opp arg1
  have u99 : P 162 := Classical.byContradiction fun opp => cl13 u53 u54 u56 u59 u55 u60 u57 u58 u98 u97 u61 u62 opp u96 u95 u94 u93 u92 u63 u64
  have u100 : ¬ P 78 := fun opp => cl306 opp u99
  have u101 : ¬ P 82 := fun opp => cl307 opp u99
  have u102 : P 86 := Classical.byContradiction fun opp => cl9 u50 u43 u44 u49 u45 u46 u47 u48 u100 u90 u51 u52 u101 u91 u65 u66 opp u89 u88 u87
  have u103 : ¬ P 182 := fun opp => cl346 u99 opp
  have u104 : ¬ P 232 := fun opp => cl455 arg7 arg8 opp
  have u105 : ¬ P 231 := fun opp => cl284 arg2 opp
  have u106 : ¬ P 228 := fun opp => cl277 arg8 opp
  have u107 : ¬ P 281 := fun opp => cl301 arg5 opp
  have u108 : ¬ P 280 := fun opp => cl285 arg5 opp
  have u109 : ¬ P 282 := fun opp => cl302 arg4 opp
  have u110 : P 283 := Classical.byContradiction fun opp => cl21 u108 u107 u109 opp u36
  have u111 : ¬ P 203 := fun opp => cl418 opp u110
  have u112 : ¬ P 211 := fun opp => cl206 opp u110
  have u113 : ¬ P 207 := fun opp => cl353 opp u110
  have u114 : ¬ P 208 := fun opp => cl203 arg8 opp
  have u115 : P 0 := Classical.byContradiction fun opp => cl522 u83 opp u35 arg6 u67
  have u116 : ¬ P 209 := fun opp => cl204 u115 opp
  have u117 : ¬ P 210 := fun opp => cl205 u115 opp
  have u118 : ¬ P 272 := fun opp => cl481 arg3 arg8 opp
  have u119 : ¬ P 267 := fun opp => cl565 opp u87 u88 u84 u91 arg7 u89
  have u120 : ¬ P 268 := fun opp => cl484 arg3 arg8 opp
  have u121 : ¬ P 263 := fun opp => cl586 opp u97 u86 arg7 arg8
  have u122 : ¬ P 99 := fun opp => cl470 arg3 opp arg5
  have u123 : ¬ P 271 := fun opp => cl595 opp u122 arg7
  have u124 : P 264 := Classical.byContradiction fun opp => cl19 u11 u12 u13 u14 u15 u16 u17 u18 u121 opp u19 u20 u119 u120 u21 u22 u123 u118 u23 u24
  have u125 : ¬ P 212 := fun opp => cl472 opp u124 arg5
  have u126 : P 204 := Classical.byContradiction fun opp => cl16 u25 u26 u27 u28 u29 u30 u31 u32 u111 opp u33 u34 u113 u114 u116 u117 u112 u125 u37 u38
  have u127 : ¬ P 224 := fun opp => cl242 u126 opp
  have u128 : ¬ P 223 := fun opp => cl271 opp arg1
  have u129 : P 227 := Classical.byContradiction fun opp => cl17 u1 u2 u3 u4 u5 u8 u6 u7 u128 u127 u9 u10 opp u106 u39 u40 u105 u104 u41 u42
  have u130 : ¬ P 186 := fun opp => cl367 arg2 opp
  have u131 : ¬ P 179 := fun opp => cl311 opp u124
  have u132 : ¬ P 183 := fun opp => cl312 opp u110
  have u133 : ¬ P 21 := fun opp => cl195 u84 opp
  have u134 : ¬ P 23 := fun opp => cl362 opp arg7
  have u135 : ¬ P 24 := fun opp => cl364 opp arg7
  have u136 : ¬ P 16 := fun opp => cl368 u86 opp
  have u137 : ¬ P 18 := fun opp => cl538 opp u84
  have u138 : ¬ P 17 := fun opp => cl369 u86 opp
  have u139 : P 15 := Classical.byContradiction fun opp => cl4 opp u136 u138 u137 u0
  have u140 : ¬ P 20 := fun opp => cl194 u139 opp
  have u141 : P 22 := Classical.byContradiction fun opp => cl5 u140 u133 opp u134 u135
  have u142 : ¬ P 27 := fun opp => cl343 u141 opp
  have u143 : ¬ P 26 := fun opp => cl342 u84 opp
  have u144 : ¬ P 178 := fun opp => cl310 arg0 opp
  have u145 : P 187 := Classical.byContradiction fun opp => cl14 u81 u80 u79 u78 u77 u76 u75 u74 u144 u131 u73 u72 u103 u132 u71 u70 u130 opp u69 u68
  have u146 : ¬ P 25 := fun opp => cl502 u115 u86 u84 u139 u141 opp arg4 arg7 arg8 u126 arg5 u110 u99 arg3 u102 arg2 u129 arg1 u124 arg0 u145
  have u147 : ¬ P 29 := fun opp => cl508 u115 u86 u84 u139 u141 opp arg4 arg7 arg8 u126 arg5 arg1 arg3 u102 arg2 u99 u129 u124 u110 arg0 u145
  have u148 : ¬ P 28 := fun opp => cl505 u115 u86 u84 u139 u141 opp arg1 arg7 arg3 arg8 u124 arg2 u99 u110 arg5 u102 arg4 u126 u129 arg0 u145
  exact cl6 u146 u143 u142 u148 u147

private theorem rup599 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl131 : Clause131 P)
    (cl132 : Clause132 P)
    (cl133 : Clause133 P)
    (cl134 : Clause134 P)
    (cl135 : Clause135 P)
    (cl136 : Clause136 P)
    (cl137 : Clause137 P)
    (cl138 : Clause138 P)
    (cl155 : Clause155 P)
    (cl156 : Clause156 P)
    (cl157 : Clause157 P)
    (cl158 : Clause158 P)
    (cl176 : Clause176 P)
    (cl177 : Clause177 P)
    (cl561 : Clause561 P)
    (cl44 : Clause44 P)
    (cl45 : Clause45 P)
    (cl46 : Clause46 P)
    (cl47 : Clause47 P)
    (cl48 : Clause48 P)
    (cl49 : Clause49 P)
    (cl50 : Clause50 P)
    (cl51 : Clause51 P)
    (cl52 : Clause52 P)
    (cl53 : Clause53 P)
    (cl98 : Clause98 P)
    (cl150 : Clause150 P)
    (cl99 : Clause99 P)
    (cl100 : Clause100 P)
    (cl101 : Clause101 P)
    (cl102 : Clause102 P)
    (cl151 : Clause151 P)
    (cl170 : Clause170 P)
    (cl103 : Clause103 P)
    (cl104 : Clause104 P)
    (cl179 : Clause179 P)
    (cl105 : Clause105 P)
    (cl584 : Clause584 P)
    (cl54 : Clause54 P)
    (cl55 : Clause55 P)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl139 : Clause139 P)
    (cl140 : Clause140 P)
    (cl141 : Clause141 P)
    (cl148 : Clause148 P)
    (cl142 : Clause142 P)
    (cl143 : Clause143 P)
    (cl149 : Clause149 P)
    (cl178 : Clause178 P)
    (cl144 : Clause144 P)
    (cl145 : Clause145 P)
    (cl146 : Clause146 P)
    (cl147 : Clause147 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl56 : Clause56 P)
    (cl57 : Clause57 P)
    (cl73 : Clause73 P)
    (cl72 : Clause72 P)
    (cl71 : Clause71 P)
    (cl70 : Clause70 P)
    (cl69 : Clause69 P)
    (cl68 : Clause68 P)
    (cl67 : Clause67 P)
    (cl66 : Clause66 P)
    (cl65 : Clause65 P)
    (cl64 : Clause64 P)
    (cl63 : Clause63 P)
    (cl62 : Clause62 P)
    (cl61 : Clause61 P)
    (cl60 : Clause60 P)
    (cl213 : Clause213 P)
    (cl214 : Clause214 P)
    (cl297 : Clause297 P)
    (cl303 : Clause303 P)
    (cl585 : Clause585 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl293 : Clause293 P)
    (cl347 : Clause347 P)
    (cl468 : Clause468 P)
    (cl13 : Clause13 P)
    (cl298 : Clause298 P)
    (cl443 : Clause443 P)
    (cl254 : Clause254 P)
    (cl292 : Clause292 P)
    (cl8 : Clause8 P)
    (cl470 : Clause470 P)
    (cl211 : Clause211 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl382 : Clause382 P)
    (cl396 : Clause396 P)
    (cl2 : Clause2 P)
    (cl228 : Clause228 P)
    (cl469 : Clause469 P)
    (cl226 : Clause226 P)
    (cl307 : Clause307 P)
    (cl308 : Clause308 P)
    (cl306 : Clause306 P)
    (cl227 : Clause227 P)
    (cl9 : Clause9 P)
    (cl313 : Clause313 P)
    (cl301 : Clause301 P)
    (cl285 : Clause285 P)
    (cl481 : Clause481 P)
    (cl565 : Clause565 P)
    (cl484 : Clause484 P)
    (cl276 : Clause276 P)
    (cl586 : Clause586 P)
    (cl19 : Clause19 P)
    (cl275 : Clause275 P)
    (cl21 : Clause21 P)
    (cl449 : Clause449 P)
    (cl580 : Clause580 P)
    (cl196 : Clause196 P)
    (cl322 : Clause322 P)
    (cl15 : Clause15 P)
    (cl598 : Clause598 P)
    (cl10 : Clause10 P)
    (cl312 : Clause312 P)
    (cl311 : Clause311 P)
    (cl522 : Clause522 P)
    (cl195 : Clause195 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl194 : Clause194 P)
    (cl5 : Clause5 P)
    (cl346 : Clause346 P)
    (cl367 : Clause367 P)
    (cl503 : Clause503 P)
    (cl504 : Clause504 P)
    (cl14 : Clause14 P) : Clause599 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 255 := fun opp => cl131 opp
  have u2 : ¬ P 256 := fun opp => cl132 opp
  have u3 : ¬ P 257 := fun opp => cl133 opp
  have u4 : ¬ P 258 := fun opp => cl134 opp
  have u5 : ¬ P 259 := fun opp => cl135 opp
  have u6 : ¬ P 260 := fun opp => cl136 opp
  have u7 : ¬ P 261 := fun opp => cl137 opp
  have u8 : ¬ P 262 := fun opp => cl138 opp
  have u9 : ¬ P 265 := fun opp => cl155 opp
  have u10 : ¬ P 266 := fun opp => cl156 opp
  have u11 : ¬ P 269 := fun opp => cl157 opp
  have u12 : ¬ P 270 := fun opp => cl158 opp
  have u13 : ¬ P 273 := fun opp => cl176 opp
  have u14 : ¬ P 274 := fun opp => cl177 opp
  have u15 : ¬ P 284 := fun opp => cl561 opp
  have u16 : ¬ P 90 := fun opp => cl44 opp
  have u17 : ¬ P 91 := fun opp => cl45 opp
  have u18 : ¬ P 92 := fun opp => cl46 opp
  have u19 : ¬ P 93 := fun opp => cl47 opp
  have u20 : ¬ P 94 := fun opp => cl48 opp
  have u21 : ¬ P 95 := fun opp => cl49 opp
  have u22 : ¬ P 96 := fun opp => cl50 opp
  have u23 : ¬ P 97 := fun opp => cl51 opp
  have u24 : ¬ P 100 := fun opp => cl52 opp
  have u25 : ¬ P 101 := fun opp => cl53 opp
  have u26 : ¬ P 71 := fun opp => cl98 opp
  have u27 : ¬ P 72 := fun opp => cl150 opp
  have u28 : ¬ P 74 := fun opp => cl99 opp
  have u29 : ¬ P 75 := fun opp => cl100 opp
  have u30 : ¬ P 76 := fun opp => cl101 opp
  have u31 : ¬ P 77 := fun opp => cl102 opp
  have u32 : ¬ P 73 := fun opp => cl151 opp
  have u33 : ¬ P 70 := fun opp => cl170 opp
  have u34 : ¬ P 80 := fun opp => cl103 opp
  have u35 : ¬ P 81 := fun opp => cl104 opp
  have u36 : ¬ P 84 := fun opp => cl179 opp
  have u37 : ¬ P 85 := fun opp => cl105 opp
  have u38 : ¬ P 9 := fun opp => cl584 opp
  have u39 : ¬ P 104 := fun opp => cl54 opp
  have u40 : ¬ P 105 := fun opp => cl55 opp
  have u41 : ¬ P 50 := fun opp => cl84 opp
  have u42 : ¬ P 52 := fun opp => cl125 opp
  have u43 : ¬ P 54 := fun opp => cl85 opp
  have u44 : ¬ P 55 := fun opp => cl86 opp
  have u45 : ¬ P 56 := fun opp => cl87 opp
  have u46 : ¬ P 57 := fun opp => cl88 opp
  have u47 : ¬ P 53 := fun opp => cl126 opp
  have u48 : ¬ P 51 := fun opp => cl163 opp
  have u49 : ¬ P 60 := fun opp => cl165 opp
  have u50 : ¬ P 61 := fun opp => cl166 opp
  have u51 : ¬ P 64 := fun opp => cl89 opp
  have u52 : ¬ P 65 := fun opp => cl90 opp
  have u53 : ¬ P 150 := fun opp => cl139 opp
  have u54 : ¬ P 151 := fun opp => cl140 opp
  have u55 : ¬ P 154 := fun opp => cl141 opp
  have u56 : ¬ P 152 := fun opp => cl148 opp
  have u57 : ¬ P 156 := fun opp => cl142 opp
  have u58 : ¬ P 157 := fun opp => cl143 opp
  have u59 : ¬ P 153 := fun opp => cl149 opp
  have u60 : ¬ P 155 := fun opp => cl178 opp
  have u61 : ¬ P 160 := fun opp => cl144 opp
  have u62 : ¬ P 161 := fun opp => cl145 opp
  have u63 : ¬ P 168 := fun opp => cl146 opp
  have u64 : ¬ P 169 := fun opp => cl147 opp
  have u65 : ¬ P 68 := fun opp => cl96 opp
  have u66 : ¬ P 69 := fun opp => cl97 opp
  have u67 : ¬ P 108 := fun opp => cl56 opp
  have u68 : ¬ P 109 := fun opp => cl57 opp
  have u69 : ¬ P 189 := fun opp => cl73 opp
  have u70 : ¬ P 188 := fun opp => cl72 opp
  have u71 : ¬ P 185 := fun opp => cl71 opp
  have u72 : ¬ P 184 := fun opp => cl70 opp
  have u73 : ¬ P 181 := fun opp => cl69 opp
  have u74 : ¬ P 180 := fun opp => cl68 opp
  have u75 : ¬ P 177 := fun opp => cl67 opp
  have u76 : ¬ P 176 := fun opp => cl66 opp
  have u77 : ¬ P 175 := fun opp => cl65 opp
  have u78 : ¬ P 174 := fun opp => cl64 opp
  have u79 : ¬ P 173 := fun opp => cl63 opp
  have u80 : ¬ P 172 := fun opp => cl62 opp
  have u81 : ¬ P 171 := fun opp => cl61 opp
  have u82 : ¬ P 170 := fun opp => cl60 opp
  have u83 : ¬ P 107 := fun opp => cl213 arg7 opp
  have u84 : ¬ P 59 := fun opp => cl214 arg7 opp
  have u85 : ¬ P 167 := fun opp => cl297 arg8 opp
  have u86 : ¬ P 158 := fun opp => cl303 opp arg6
  have u87 : P 11 := Classical.byContradiction fun opp => cl585 opp arg7
  have u88 : ¬ P 165 := fun opp => cl295 u87 opp
  have u89 : ¬ P 164 := fun opp => cl294 u87 opp
  have u90 : ¬ P 163 := fun opp => cl293 arg8 opp
  have u91 : ¬ P 166 := fun opp => cl347 arg5 opp
  have u92 : ¬ P 159 := fun opp => cl468 arg8 opp arg2
  have u93 : P 162 := Classical.byContradiction fun opp => cl13 u53 u54 u56 u59 u55 u60 u57 u58 u86 u92 u61 u62 opp u90 u89 u88 u91 u85 u63 u64
  have u94 : ¬ P 62 := fun opp => cl298 opp u93
  have u95 : ¬ P 66 := fun opp => cl443 u87 opp arg6
  have u96 : ¬ P 63 := fun opp => cl254 arg7 opp
  have u97 : ¬ P 58 := fun opp => cl292 opp u93
  have u98 : P 67 := Classical.byContradiction fun opp => cl8 u41 u48 u42 u47 u43 u44 u45 u46 u97 u84 u49 u50 u94 u96 u51 u52 u95 opp u65 u66
  have u99 : ¬ P 99 := fun opp => cl470 u98 opp arg2
  have u100 : ¬ P 103 := fun opp => cl211 arg7 opp
  have u101 : ¬ P 14 := fun opp => cl185 opp arg7
  have u102 : ¬ P 6 := fun opp => cl524 opp u101
  have u103 : ¬ P 8 := fun opp => cl382 opp u87
  have u104 : ¬ P 5 := fun opp => cl396 opp arg1
  have u105 : P 7 := Classical.byContradiction fun opp => cl2 u104 u102 opp u103 u38
  have u106 : ¬ P 89 := fun opp => cl228 u105 opp
  have u107 : ¬ P 79 := fun opp => cl469 u98 opp arg2
  have u108 : ¬ P 87 := fun opp => cl226 opp arg8
  have u109 : ¬ P 82 := fun opp => cl307 opp u93
  have u110 : ¬ P 83 := fun opp => cl308 u98 opp
  have u111 : ¬ P 78 := fun opp => cl306 opp u93
  have u112 : ¬ P 88 := fun opp => cl227 u105 opp
  have u113 : P 86 := Classical.byContradiction fun opp => cl9 u33 u26 u27 u32 u28 u29 u30 u31 u111 u107 u34 u35 u109 u110 u36 u37 opp u108 u112 u106
  have u114 : ¬ P 106 := fun opp => cl313 u113 opp
  have u115 : ¬ P 281 := fun opp => cl301 arg2 opp
  have u116 : ¬ P 280 := fun opp => cl285 arg2 opp
  have u117 : ¬ P 272 := fun opp => cl481 u98 arg8 opp
  have u118 : ¬ P 267 := fun opp => cl565 opp u106 u112 u87 u110 arg7 u108
  have u119 : ¬ P 268 := fun opp => cl484 u98 arg8 opp
  have u120 : ¬ P 271 := fun opp => cl276 arg4 opp
  have u121 : ¬ P 263 := fun opp => cl586 opp u92 u105 arg7 arg8
  have u122 : P 264 := Classical.byContradiction fun opp => cl19 u1 u2 u3 u4 u5 u6 u7 u8 u121 opp u9 u10 u118 u119 u11 u12 u120 u117 u13 u14
  have u123 : ¬ P 282 := fun opp => cl275 u122 opp
  have u124 : P 283 := Classical.byContradiction fun opp => cl21 u116 u115 u123 opp u15
  have u125 : ¬ P 191 := fun opp => cl449 arg8 opp u124
  have u126 : ¬ P 194 := fun opp => cl580 opp arg7 arg8
  have u127 : ¬ P 190 := fun opp => cl196 opp arg2
  have u128 : ¬ P 193 := fun opp => cl322 opp u124
  have u129 : P 192 := Classical.byContradiction fun opp => cl15 u127 u125 opp u128 u126
  have u130 : ¬ P 98 := fun opp => cl598 opp arg6 arg5 u98 u129 arg2 u104 arg7 arg8
  have u131 : P 102 := Classical.byContradiction fun opp => cl10 u16 u17 u18 u19 u20 u21 u22 u23 u130 u99 u24 u25 opp u100 u39 u40 u114 u83 u67 u68
  have u132 : ¬ P 183 := fun opp => cl312 opp u124
  have u133 : ¬ P 179 := fun opp => cl311 opp u122
  have u134 : P 0 := Classical.byContradiction fun opp => cl522 u102 opp u0 u104 u38
  have u135 : ¬ P 21 := fun opp => cl195 u87 opp
  have u136 : ¬ P 23 := fun opp => cl362 opp arg7
  have u137 : ¬ P 24 := fun opp => cl364 opp arg7
  have u138 : ¬ P 20 := fun opp => cl194 arg1 opp
  have u139 : P 22 := Classical.byContradiction fun opp => cl5 u138 u135 opp u136 u137
  have u140 : ¬ P 182 := fun opp => cl346 u93 opp
  have u141 : ¬ P 186 := fun opp => cl367 arg5 opp
  have u142 : ¬ P 178 := fun opp => cl503 u134 u105 u87 arg1 u139 arg0 u129 arg7 arg8 arg3 arg2 u124 u93 u98 u113 arg5 arg4 arg6 u122 u131 opp
  have u143 : ¬ P 187 := fun opp => cl504 u134 u105 u87 arg1 u139 arg0 u129 arg7 arg8 arg3 arg2 u124 u93 u98 u113 arg5 arg4 arg6 u122 u131 opp
  exact cl14 u82 u81 u80 u79 u78 u77 u76 u75 u142 u133 u74 u73 u140 u132 u72 u71 u141 u143 u70 u69

private theorem rup600 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl131 : Clause131 P)
    (cl132 : Clause132 P)
    (cl133 : Clause133 P)
    (cl134 : Clause134 P)
    (cl135 : Clause135 P)
    (cl136 : Clause136 P)
    (cl137 : Clause137 P)
    (cl138 : Clause138 P)
    (cl155 : Clause155 P)
    (cl156 : Clause156 P)
    (cl157 : Clause157 P)
    (cl158 : Clause158 P)
    (cl176 : Clause176 P)
    (cl177 : Clause177 P)
    (cl561 : Clause561 P)
    (cl44 : Clause44 P)
    (cl45 : Clause45 P)
    (cl46 : Clause46 P)
    (cl47 : Clause47 P)
    (cl48 : Clause48 P)
    (cl49 : Clause49 P)
    (cl50 : Clause50 P)
    (cl51 : Clause51 P)
    (cl52 : Clause52 P)
    (cl53 : Clause53 P)
    (cl98 : Clause98 P)
    (cl150 : Clause150 P)
    (cl99 : Clause99 P)
    (cl100 : Clause100 P)
    (cl101 : Clause101 P)
    (cl102 : Clause102 P)
    (cl151 : Clause151 P)
    (cl170 : Clause170 P)
    (cl103 : Clause103 P)
    (cl104 : Clause104 P)
    (cl179 : Clause179 P)
    (cl105 : Clause105 P)
    (cl584 : Clause584 P)
    (cl54 : Clause54 P)
    (cl55 : Clause55 P)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl139 : Clause139 P)
    (cl140 : Clause140 P)
    (cl141 : Clause141 P)
    (cl148 : Clause148 P)
    (cl142 : Clause142 P)
    (cl143 : Clause143 P)
    (cl149 : Clause149 P)
    (cl178 : Clause178 P)
    (cl144 : Clause144 P)
    (cl145 : Clause145 P)
    (cl146 : Clause146 P)
    (cl147 : Clause147 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl56 : Clause56 P)
    (cl57 : Clause57 P)
    (cl73 : Clause73 P)
    (cl72 : Clause72 P)
    (cl71 : Clause71 P)
    (cl70 : Clause70 P)
    (cl69 : Clause69 P)
    (cl68 : Clause68 P)
    (cl67 : Clause67 P)
    (cl66 : Clause66 P)
    (cl65 : Clause65 P)
    (cl64 : Clause64 P)
    (cl63 : Clause63 P)
    (cl62 : Clause62 P)
    (cl61 : Clause61 P)
    (cl60 : Clause60 P)
    (cl213 : Clause213 P)
    (cl214 : Clause214 P)
    (cl297 : Clause297 P)
    (cl303 : Clause303 P)
    (cl585 : Clause585 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl293 : Clause293 P)
    (cl347 : Clause347 P)
    (cl468 : Clause468 P)
    (cl13 : Clause13 P)
    (cl298 : Clause298 P)
    (cl443 : Clause443 P)
    (cl254 : Clause254 P)
    (cl292 : Clause292 P)
    (cl8 : Clause8 P)
    (cl470 : Clause470 P)
    (cl211 : Clause211 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl382 : Clause382 P)
    (cl396 : Clause396 P)
    (cl2 : Clause2 P)
    (cl228 : Clause228 P)
    (cl469 : Clause469 P)
    (cl226 : Clause226 P)
    (cl307 : Clause307 P)
    (cl308 : Clause308 P)
    (cl306 : Clause306 P)
    (cl227 : Clause227 P)
    (cl9 : Clause9 P)
    (cl313 : Clause313 P)
    (cl301 : Clause301 P)
    (cl285 : Clause285 P)
    (cl481 : Clause481 P)
    (cl565 : Clause565 P)
    (cl484 : Clause484 P)
    (cl276 : Clause276 P)
    (cl586 : Clause586 P)
    (cl19 : Clause19 P)
    (cl275 : Clause275 P)
    (cl21 : Clause21 P)
    (cl449 : Clause449 P)
    (cl580 : Clause580 P)
    (cl196 : Clause196 P)
    (cl322 : Clause322 P)
    (cl15 : Clause15 P)
    (cl598 : Clause598 P)
    (cl10 : Clause10 P)
    (cl312 : Clause312 P)
    (cl311 : Clause311 P)
    (cl522 : Clause522 P)
    (cl195 : Clause195 P)
    (cl362 : Clause362 P)
    (cl364 : Clause364 P)
    (cl194 : Clause194 P)
    (cl5 : Clause5 P)
    (cl346 : Clause346 P)
    (cl367 : Clause367 P)
    (cl506 : Clause506 P)
    (cl507 : Clause507 P)
    (cl14 : Clause14 P) : Clause600 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 255 := fun opp => cl131 opp
  have u2 : ¬ P 256 := fun opp => cl132 opp
  have u3 : ¬ P 257 := fun opp => cl133 opp
  have u4 : ¬ P 258 := fun opp => cl134 opp
  have u5 : ¬ P 259 := fun opp => cl135 opp
  have u6 : ¬ P 260 := fun opp => cl136 opp
  have u7 : ¬ P 261 := fun opp => cl137 opp
  have u8 : ¬ P 262 := fun opp => cl138 opp
  have u9 : ¬ P 265 := fun opp => cl155 opp
  have u10 : ¬ P 266 := fun opp => cl156 opp
  have u11 : ¬ P 269 := fun opp => cl157 opp
  have u12 : ¬ P 270 := fun opp => cl158 opp
  have u13 : ¬ P 273 := fun opp => cl176 opp
  have u14 : ¬ P 274 := fun opp => cl177 opp
  have u15 : ¬ P 284 := fun opp => cl561 opp
  have u16 : ¬ P 90 := fun opp => cl44 opp
  have u17 : ¬ P 91 := fun opp => cl45 opp
  have u18 : ¬ P 92 := fun opp => cl46 opp
  have u19 : ¬ P 93 := fun opp => cl47 opp
  have u20 : ¬ P 94 := fun opp => cl48 opp
  have u21 : ¬ P 95 := fun opp => cl49 opp
  have u22 : ¬ P 96 := fun opp => cl50 opp
  have u23 : ¬ P 97 := fun opp => cl51 opp
  have u24 : ¬ P 100 := fun opp => cl52 opp
  have u25 : ¬ P 101 := fun opp => cl53 opp
  have u26 : ¬ P 71 := fun opp => cl98 opp
  have u27 : ¬ P 72 := fun opp => cl150 opp
  have u28 : ¬ P 74 := fun opp => cl99 opp
  have u29 : ¬ P 75 := fun opp => cl100 opp
  have u30 : ¬ P 76 := fun opp => cl101 opp
  have u31 : ¬ P 77 := fun opp => cl102 opp
  have u32 : ¬ P 73 := fun opp => cl151 opp
  have u33 : ¬ P 70 := fun opp => cl170 opp
  have u34 : ¬ P 80 := fun opp => cl103 opp
  have u35 : ¬ P 81 := fun opp => cl104 opp
  have u36 : ¬ P 84 := fun opp => cl179 opp
  have u37 : ¬ P 85 := fun opp => cl105 opp
  have u38 : ¬ P 9 := fun opp => cl584 opp
  have u39 : ¬ P 104 := fun opp => cl54 opp
  have u40 : ¬ P 105 := fun opp => cl55 opp
  have u41 : ¬ P 50 := fun opp => cl84 opp
  have u42 : ¬ P 52 := fun opp => cl125 opp
  have u43 : ¬ P 54 := fun opp => cl85 opp
  have u44 : ¬ P 55 := fun opp => cl86 opp
  have u45 : ¬ P 56 := fun opp => cl87 opp
  have u46 : ¬ P 57 := fun opp => cl88 opp
  have u47 : ¬ P 53 := fun opp => cl126 opp
  have u48 : ¬ P 51 := fun opp => cl163 opp
  have u49 : ¬ P 60 := fun opp => cl165 opp
  have u50 : ¬ P 61 := fun opp => cl166 opp
  have u51 : ¬ P 64 := fun opp => cl89 opp
  have u52 : ¬ P 65 := fun opp => cl90 opp
  have u53 : ¬ P 150 := fun opp => cl139 opp
  have u54 : ¬ P 151 := fun opp => cl140 opp
  have u55 : ¬ P 154 := fun opp => cl141 opp
  have u56 : ¬ P 152 := fun opp => cl148 opp
  have u57 : ¬ P 156 := fun opp => cl142 opp
  have u58 : ¬ P 157 := fun opp => cl143 opp
  have u59 : ¬ P 153 := fun opp => cl149 opp
  have u60 : ¬ P 155 := fun opp => cl178 opp
  have u61 : ¬ P 160 := fun opp => cl144 opp
  have u62 : ¬ P 161 := fun opp => cl145 opp
  have u63 : ¬ P 168 := fun opp => cl146 opp
  have u64 : ¬ P 169 := fun opp => cl147 opp
  have u65 : ¬ P 68 := fun opp => cl96 opp
  have u66 : ¬ P 69 := fun opp => cl97 opp
  have u67 : ¬ P 108 := fun opp => cl56 opp
  have u68 : ¬ P 109 := fun opp => cl57 opp
  have u69 : ¬ P 189 := fun opp => cl73 opp
  have u70 : ¬ P 188 := fun opp => cl72 opp
  have u71 : ¬ P 185 := fun opp => cl71 opp
  have u72 : ¬ P 184 := fun opp => cl70 opp
  have u73 : ¬ P 181 := fun opp => cl69 opp
  have u74 : ¬ P 180 := fun opp => cl68 opp
  have u75 : ¬ P 177 := fun opp => cl67 opp
  have u76 : ¬ P 176 := fun opp => cl66 opp
  have u77 : ¬ P 175 := fun opp => cl65 opp
  have u78 : ¬ P 174 := fun opp => cl64 opp
  have u79 : ¬ P 173 := fun opp => cl63 opp
  have u80 : ¬ P 172 := fun opp => cl62 opp
  have u81 : ¬ P 171 := fun opp => cl61 opp
  have u82 : ¬ P 170 := fun opp => cl60 opp
  have u83 : ¬ P 107 := fun opp => cl213 arg7 opp
  have u84 : ¬ P 59 := fun opp => cl214 arg7 opp
  have u85 : ¬ P 167 := fun opp => cl297 arg8 opp
  have u86 : ¬ P 158 := fun opp => cl303 opp arg6
  have u87 : P 11 := Classical.byContradiction fun opp => cl585 opp arg7
  have u88 : ¬ P 165 := fun opp => cl295 u87 opp
  have u89 : ¬ P 164 := fun opp => cl294 u87 opp
  have u90 : ¬ P 163 := fun opp => cl293 arg8 opp
  have u91 : ¬ P 166 := fun opp => cl347 arg5 opp
  have u92 : ¬ P 159 := fun opp => cl468 arg8 opp arg2
  have u93 : P 162 := Classical.byContradiction fun opp => cl13 u53 u54 u56 u59 u55 u60 u57 u58 u86 u92 u61 u62 opp u90 u89 u88 u91 u85 u63 u64
  have u94 : ¬ P 62 := fun opp => cl298 opp u93
  have u95 : ¬ P 66 := fun opp => cl443 u87 opp arg6
  have u96 : ¬ P 63 := fun opp => cl254 arg7 opp
  have u97 : ¬ P 58 := fun opp => cl292 opp u93
  have u98 : P 67 := Classical.byContradiction fun opp => cl8 u41 u48 u42 u47 u43 u44 u45 u46 u97 u84 u49 u50 u94 u96 u51 u52 u95 opp u65 u66
  have u99 : ¬ P 99 := fun opp => cl470 u98 opp arg2
  have u100 : ¬ P 103 := fun opp => cl211 arg7 opp
  have u101 : ¬ P 14 := fun opp => cl185 opp arg7
  have u102 : ¬ P 6 := fun opp => cl524 opp u101
  have u103 : ¬ P 8 := fun opp => cl382 opp u87
  have u104 : ¬ P 5 := fun opp => cl396 opp arg1
  have u105 : P 7 := Classical.byContradiction fun opp => cl2 u104 u102 opp u103 u38
  have u106 : ¬ P 89 := fun opp => cl228 u105 opp
  have u107 : ¬ P 79 := fun opp => cl469 u98 opp arg2
  have u108 : ¬ P 87 := fun opp => cl226 opp arg8
  have u109 : ¬ P 82 := fun opp => cl307 opp u93
  have u110 : ¬ P 83 := fun opp => cl308 u98 opp
  have u111 : ¬ P 78 := fun opp => cl306 opp u93
  have u112 : ¬ P 88 := fun opp => cl227 u105 opp
  have u113 : P 86 := Classical.byContradiction fun opp => cl9 u33 u26 u27 u32 u28 u29 u30 u31 u111 u107 u34 u35 u109 u110 u36 u37 opp u108 u112 u106
  have u114 : ¬ P 106 := fun opp => cl313 u113 opp
  have u115 : ¬ P 281 := fun opp => cl301 arg2 opp
  have u116 : ¬ P 280 := fun opp => cl285 arg2 opp
  have u117 : ¬ P 272 := fun opp => cl481 u98 arg8 opp
  have u118 : ¬ P 267 := fun opp => cl565 opp u106 u112 u87 u110 arg7 u108
  have u119 : ¬ P 268 := fun opp => cl484 u98 arg8 opp
  have u120 : ¬ P 271 := fun opp => cl276 arg4 opp
  have u121 : ¬ P 263 := fun opp => cl586 opp u92 u105 arg7 arg8
  have u122 : P 264 := Classical.byContradiction fun opp => cl19 u1 u2 u3 u4 u5 u6 u7 u8 u121 opp u9 u10 u118 u119 u11 u12 u120 u117 u13 u14
  have u123 : ¬ P 282 := fun opp => cl275 u122 opp
  have u124 : P 283 := Classical.byContradiction fun opp => cl21 u116 u115 u123 opp u15
  have u125 : ¬ P 191 := fun opp => cl449 arg8 opp u124
  have u126 : ¬ P 194 := fun opp => cl580 opp arg7 arg8
  have u127 : ¬ P 190 := fun opp => cl196 opp arg2
  have u128 : ¬ P 193 := fun opp => cl322 opp u124
  have u129 : P 192 := Classical.byContradiction fun opp => cl15 u127 u125 opp u128 u126
  have u130 : ¬ P 98 := fun opp => cl598 opp arg6 arg5 u98 u129 arg2 u104 arg7 arg8
  have u131 : P 102 := Classical.byContradiction fun opp => cl10 u16 u17 u18 u19 u20 u21 u22 u23 u130 u99 u24 u25 opp u100 u39 u40 u114 u83 u67 u68
  have u132 : ¬ P 183 := fun opp => cl312 opp u124
  have u133 : ¬ P 179 := fun opp => cl311 opp u122
  have u134 : P 0 := Classical.byContradiction fun opp => cl522 u102 opp u0 u104 u38
  have u135 : ¬ P 21 := fun opp => cl195 u87 opp
  have u136 : ¬ P 23 := fun opp => cl362 opp arg7
  have u137 : ¬ P 24 := fun opp => cl364 opp arg7
  have u138 : ¬ P 20 := fun opp => cl194 arg1 opp
  have u139 : P 22 := Classical.byContradiction fun opp => cl5 u138 u135 opp u136 u137
  have u140 : ¬ P 182 := fun opp => cl346 u93 opp
  have u141 : ¬ P 186 := fun opp => cl367 arg5 opp
  have u142 : ¬ P 178 := fun opp => cl506 u134 u105 u87 arg1 u139 arg0 arg6 arg7 u98 arg8 u122 arg5 u93 u124 arg2 u113 u129 arg3 arg4 u131 opp
  have u143 : ¬ P 187 := fun opp => cl507 u134 u105 u87 arg1 u139 arg0 arg6 arg7 u98 arg8 u122 arg5 u93 u124 arg2 u113 u129 arg3 arg4 u131 opp
  exact cl14 u82 u81 u80 u79 u78 u77 u76 u75 u142 u133 u74 u73 u140 u132 u72 u71 u141 u143 u70 u69

private theorem rup601 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl139 : Clause139 P)
    (cl140 : Clause140 P)
    (cl141 : Clause141 P)
    (cl148 : Clause148 P)
    (cl142 : Clause142 P)
    (cl143 : Clause143 P)
    (cl149 : Clause149 P)
    (cl178 : Clause178 P)
    (cl144 : Clause144 P)
    (cl145 : Clause145 P)
    (cl146 : Clause146 P)
    (cl147 : Clause147 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl105 : Clause105 P)
    (cl179 : Clause179 P)
    (cl104 : Clause104 P)
    (cl103 : Clause103 P)
    (cl170 : Clause170 P)
    (cl151 : Clause151 P)
    (cl102 : Clause102 P)
    (cl101 : Clause101 P)
    (cl100 : Clause100 P)
    (cl99 : Clause99 P)
    (cl150 : Clause150 P)
    (cl98 : Clause98 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl561 : Clause561 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl73 : Clause73 P)
    (cl72 : Clause72 P)
    (cl71 : Clause71 P)
    (cl70 : Clause70 P)
    (cl69 : Clause69 P)
    (cl68 : Clause68 P)
    (cl67 : Clause67 P)
    (cl66 : Clause66 P)
    (cl65 : Clause65 P)
    (cl64 : Clause64 P)
    (cl63 : Clause63 P)
    (cl62 : Clause62 P)
    (cl61 : Clause61 P)
    (cl60 : Clause60 P)
    (cl214 : Clause214 P)
    (cl297 : Clause297 P)
    (cl303 : Clause303 P)
    (cl585 : Clause585 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl293 : Clause293 P)
    (cl347 : Clause347 P)
    (cl468 : Clause468 P)
    (cl13 : Clause13 P)
    (cl298 : Clause298 P)
    (cl443 : Clause443 P)
    (cl254 : Clause254 P)
    (cl292 : Clause292 P)
    (cl8 : Clause8 P)
    (cl470 : Clause470 P)
    (cl469 : Clause469 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl308 : Clause308 P)
    (cl346 : Clause346 P)
    (cl307 : Clause307 P)
    (cl306 : Clause306 P)
    (cl301 : Clause301 P)
    (cl285 : Clause285 P)
    (cl196 : Clause196 P)
    (cl276 : Clause276 P)
    (cl367 : Clause367 P)
    (cl382 : Clause382 P)
    (cl342 : Clause342 P)
    (cl195 : Clause195 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl580 : Clause580 P)
    (cl364 : Clause364 P)
    (cl362 : Clause362 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl226 : Clause226 P)
    (cl194 : Clause194 P)
    (cl396 : Clause396 P)
    (cl5 : Clause5 P)
    (cl522 : Clause522 P)
    (cl2 : Clause2 P)
    (cl343 : Clause343 P)
    (cl227 : Clause227 P)
    (cl228 : Clause228 P)
    (cl586 : Clause586 P)
    (cl9 : Clause9 P)
    (cl565 : Clause565 P)
    (cl19 : Clause19 P)
    (cl313 : Clause313 P)
    (cl275 : Clause275 P)
    (cl311 : Clause311 P)
    (cl21 : Clause21 P)
    (cl312 : Clause312 P)
    (cl322 : Clause322 P)
    (cl449 : Clause449 P)
    (cl15 : Clause15 P)
    (cl598 : Clause598 P)
    (cl10 : Clause10 P)
    (cl599 : Clause599 P)
    (cl600 : Clause600 P)
    (cl6 : Clause6 P)
    (cl509 : Clause509 P)
    (cl510 : Clause510 P)
    (cl14 : Clause14 P) : Clause601 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 64 := fun opp => cl89 opp
  have u11 : ¬ P 65 := fun opp => cl90 opp
  have u12 : ¬ P 150 := fun opp => cl139 opp
  have u13 : ¬ P 151 := fun opp => cl140 opp
  have u14 : ¬ P 154 := fun opp => cl141 opp
  have u15 : ¬ P 152 := fun opp => cl148 opp
  have u16 : ¬ P 156 := fun opp => cl142 opp
  have u17 : ¬ P 157 := fun opp => cl143 opp
  have u18 : ¬ P 153 := fun opp => cl149 opp
  have u19 : ¬ P 155 := fun opp => cl178 opp
  have u20 : ¬ P 160 := fun opp => cl144 opp
  have u21 : ¬ P 161 := fun opp => cl145 opp
  have u22 : ¬ P 168 := fun opp => cl146 opp
  have u23 : ¬ P 169 := fun opp => cl147 opp
  have u24 : ¬ P 68 := fun opp => cl96 opp
  have u25 : ¬ P 69 := fun opp => cl97 opp
  have u26 : ¬ P 4 := fun opp => cl583 opp
  have u27 : ¬ P 9 := fun opp => cl584 opp
  have u28 : ¬ P 85 := fun opp => cl105 opp
  have u29 : ¬ P 84 := fun opp => cl179 opp
  have u30 : ¬ P 81 := fun opp => cl104 opp
  have u31 : ¬ P 80 := fun opp => cl103 opp
  have u32 : ¬ P 70 := fun opp => cl170 opp
  have u33 : ¬ P 73 := fun opp => cl151 opp
  have u34 : ¬ P 77 := fun opp => cl102 opp
  have u35 : ¬ P 76 := fun opp => cl101 opp
  have u36 : ¬ P 75 := fun opp => cl100 opp
  have u37 : ¬ P 74 := fun opp => cl99 opp
  have u38 : ¬ P 72 := fun opp => cl150 opp
  have u39 : ¬ P 71 := fun opp => cl98 opp
  have u40 : ¬ P 274 := fun opp => cl177 opp
  have u41 : ¬ P 273 := fun opp => cl176 opp
  have u42 : ¬ P 270 := fun opp => cl158 opp
  have u43 : ¬ P 269 := fun opp => cl157 opp
  have u44 : ¬ P 266 := fun opp => cl156 opp
  have u45 : ¬ P 265 := fun opp => cl155 opp
  have u46 : ¬ P 262 := fun opp => cl138 opp
  have u47 : ¬ P 261 := fun opp => cl137 opp
  have u48 : ¬ P 260 := fun opp => cl136 opp
  have u49 : ¬ P 259 := fun opp => cl135 opp
  have u50 : ¬ P 258 := fun opp => cl134 opp
  have u51 : ¬ P 257 := fun opp => cl133 opp
  have u52 : ¬ P 256 := fun opp => cl132 opp
  have u53 : ¬ P 255 := fun opp => cl131 opp
  have u54 : ¬ P 284 := fun opp => cl561 opp
  have u55 : ¬ P 109 := fun opp => cl57 opp
  have u56 : ¬ P 108 := fun opp => cl56 opp
  have u57 : ¬ P 105 := fun opp => cl55 opp
  have u58 : ¬ P 104 := fun opp => cl54 opp
  have u59 : ¬ P 101 := fun opp => cl53 opp
  have u60 : ¬ P 100 := fun opp => cl52 opp
  have u61 : ¬ P 97 := fun opp => cl51 opp
  have u62 : ¬ P 96 := fun opp => cl50 opp
  have u63 : ¬ P 95 := fun opp => cl49 opp
  have u64 : ¬ P 94 := fun opp => cl48 opp
  have u65 : ¬ P 93 := fun opp => cl47 opp
  have u66 : ¬ P 92 := fun opp => cl46 opp
  have u67 : ¬ P 91 := fun opp => cl45 opp
  have u68 : ¬ P 90 := fun opp => cl44 opp
  have u69 : ¬ P 189 := fun opp => cl73 opp
  have u70 : ¬ P 188 := fun opp => cl72 opp
  have u71 : ¬ P 185 := fun opp => cl71 opp
  have u72 : ¬ P 184 := fun opp => cl70 opp
  have u73 : ¬ P 181 := fun opp => cl69 opp
  have u74 : ¬ P 180 := fun opp => cl68 opp
  have u75 : ¬ P 177 := fun opp => cl67 opp
  have u76 : ¬ P 176 := fun opp => cl66 opp
  have u77 : ¬ P 175 := fun opp => cl65 opp
  have u78 : ¬ P 174 := fun opp => cl64 opp
  have u79 : ¬ P 173 := fun opp => cl63 opp
  have u80 : ¬ P 172 := fun opp => cl62 opp
  have u81 : ¬ P 171 := fun opp => cl61 opp
  have u82 : ¬ P 170 := fun opp => cl60 opp
  have u83 : ¬ P 59 := fun opp => cl214 arg6 opp
  have u84 : ¬ P 167 := fun opp => cl297 arg7 opp
  have u85 : ¬ P 158 := fun opp => cl303 opp arg5
  have u86 : P 11 := Classical.byContradiction fun opp => cl585 opp arg6
  have u87 : ¬ P 165 := fun opp => cl295 u86 opp
  have u88 : ¬ P 164 := fun opp => cl294 u86 opp
  have u89 : ¬ P 163 := fun opp => cl293 arg7 opp
  have u90 : ¬ P 166 := fun opp => cl347 arg4 opp
  have u91 : ¬ P 159 := fun opp => cl468 arg7 opp arg1
  have u92 : P 162 := Classical.byContradiction fun opp => cl13 u12 u13 u15 u18 u14 u19 u16 u17 u85 u91 u20 u21 opp u89 u88 u87 u90 u84 u22 u23
  have u93 : ¬ P 62 := fun opp => cl298 opp u92
  have u94 : ¬ P 66 := fun opp => cl443 u86 opp arg5
  have u95 : ¬ P 63 := fun opp => cl254 arg6 opp
  have u96 : ¬ P 58 := fun opp => cl292 opp u92
  have u97 : P 67 := Classical.byContradiction fun opp => cl8 u0 u7 u1 u6 u2 u3 u4 u5 u96 u83 u8 u9 u93 u95 u10 u11 u94 opp u24 u25
  have u98 : ¬ P 99 := fun opp => cl470 u97 opp arg1
  have u99 : ¬ P 79 := fun opp => cl469 u97 opp arg1
  have u100 : ¬ P 272 := fun opp => cl481 u97 arg7 opp
  have u101 : ¬ P 268 := fun opp => cl484 u97 arg7 opp
  have u102 : ¬ P 83 := fun opp => cl308 u97 opp
  have u103 : ¬ P 182 := fun opp => cl346 u92 opp
  have u104 : ¬ P 82 := fun opp => cl307 opp u92
  have u105 : ¬ P 78 := fun opp => cl306 opp u92
  have u106 : ¬ P 281 := fun opp => cl301 arg1 opp
  have u107 : ¬ P 280 := fun opp => cl285 arg1 opp
  have u108 : ¬ P 190 := fun opp => cl196 opp arg1
  have u109 : ¬ P 271 := fun opp => cl276 arg3 opp
  have u110 : ¬ P 186 := fun opp => cl367 arg4 opp
  have u111 : ¬ P 8 := fun opp => cl382 opp u86
  have u112 : ¬ P 26 := fun opp => cl342 u86 opp
  have u113 : ¬ P 21 := fun opp => cl195 u86 opp
  have u114 : ¬ P 14 := fun opp => cl185 opp arg6
  have u115 : ¬ P 6 := fun opp => cl524 opp u114
  have u116 : ¬ P 194 := fun opp => cl580 opp arg6 arg7
  have u117 : ¬ P 24 := fun opp => cl364 opp arg6
  have u118 : ¬ P 23 := fun opp => cl362 opp arg6
  have u119 : ¬ P 107 := fun opp => cl213 arg6 opp
  have u120 : ¬ P 103 := fun opp => cl211 arg6 opp
  have u121 : ¬ P 87 := fun opp => cl226 opp arg7
  have u122 : ¬ P 20 := fun opp => cl194 arg0 opp
  have u123 : ¬ P 5 := fun opp => cl396 opp arg0
  have u124 : P 22 := Classical.byContradiction fun opp => cl5 u122 u113 opp u118 u117
  have u125 : P 0 := Classical.byContradiction fun opp => cl522 u115 opp u26 u123 u27
  have u126 : P 7 := Classical.byContradiction fun opp => cl2 u123 u115 opp u111 u27
  have u127 : ¬ P 27 := fun opp => cl343 u124 opp
  have u128 : ¬ P 88 := fun opp => cl227 u126 opp
  have u129 : ¬ P 89 := fun opp => cl228 u126 opp
  have u130 : ¬ P 263 := fun opp => cl586 opp u91 u126 arg6 arg7
  have u131 : P 86 := Classical.byContradiction fun opp => cl9 u32 u39 u38 u33 u37 u36 u35 u34 u105 u99 u31 u30 u104 u102 u29 u28 opp u121 u128 u129
  have u132 : ¬ P 267 := fun opp => cl565 opp u129 u128 u86 u102 arg6 u121
  have u133 : P 264 := Classical.byContradiction fun opp => cl19 u53 u52 u51 u50 u49 u48 u47 u46 u130 opp u45 u44 u132 u101 u43 u42 u109 u100 u41 u40
  have u134 : ¬ P 106 := fun opp => cl313 u131 opp
  have u135 : ¬ P 282 := fun opp => cl275 u133 opp
  have u136 : ¬ P 179 := fun opp => cl311 opp u133
  have u137 : P 283 := Classical.byContradiction fun opp => cl21 u107 u106 u135 opp u54
  have u138 : ¬ P 183 := fun opp => cl312 opp u137
  have u139 : ¬ P 193 := fun opp => cl322 opp u137
  have u140 : ¬ P 191 := fun opp => cl449 arg7 opp u137
  have u141 : P 192 := Classical.byContradiction fun opp => cl15 u108 u140 opp u139 u116
  have u142 : ¬ P 98 := fun opp => cl598 opp arg5 arg4 u97 u141 arg1 u123 arg6 arg7
  have u143 : P 102 := Classical.byContradiction fun opp => cl10 u68 u67 u66 u65 u64 u63 u62 u61 u142 u98 u60 u59 opp u120 u58 u57 u134 u119 u56 u55
  have u144 : ¬ P 25 := fun opp => cl599 opp arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7
  have u145 : ¬ P 28 := fun opp => cl600 opp arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7
  have u146 : P 29 := Classical.byContradiction fun opp => cl6 u144 u112 u127 u145 opp
  have u147 : ¬ P 178 := fun opp => cl509 u125 u126 u86 arg0 u124 u146 u141 arg6 arg7 arg2 arg1 arg5 u97 u131 arg4 u92 arg3 u133 u137 u143 opp
  have u148 : ¬ P 187 := fun opp => cl510 u125 u126 u86 arg0 u124 u146 u141 arg6 arg7 arg2 arg1 arg5 u97 u131 arg4 u92 arg3 u133 u137 u143 opp
  exact cl14 u82 u81 u80 u79 u78 u77 u76 u75 u147 u136 u74 u73 u103 u138 u72 u71 u110 u148 u70 u69

private theorem rup602 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl368 : Clause368 P)
    (cl397 : Clause397 P)
    (cl2 : Clause2 P) : Clause602 P := by
  intro arg0 arg1
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u2 : ¬ P 8 := fun opp => cl382 opp u1
  have u3 : ¬ P 14 := fun opp => cl185 opp arg1
  have u4 : ¬ P 6 := fun opp => cl524 opp u3
  have u5 : ¬ P 7 := fun opp => cl368 opp arg0
  have u6 : ¬ P 5 := fun opp => cl397 opp arg0
  exact cl2 u6 u4 u5 u2 u0

private theorem rup603 (P : Nat → Prop)
    (cl248 : Clause248 P)
    (cl322 : Clause322 P)
    (cl449 : Clause449 P)
    (cl442 : Clause442 P)
    (cl20 : Clause20 P)
    (cl593 : Clause593 P) : Clause603 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 278 := fun opp => cl248 opp arg0
  have u1 : ¬ P 193 := fun opp => cl322 opp arg0
  have u2 : ¬ P 191 := fun opp => cl449 arg5 opp arg0
  have u3 : ¬ P 277 := fun opp => cl442 arg2 opp arg0
  have u4 : P 276 := Classical.byContradiction fun opp => cl20 arg1 opp u3 u0 arg3
  exact cl593 u4 u1 u2 arg4

private theorem rup604 (P : Nat → Prop)
    (cl592 : Clause592 P)
    (cl593 : Clause593 P)
    (cl20 : Clause20 P)
    (cl317 : Clause317 P)
    (cl445 : Clause445 P)
    (cl15 : Clause15 P) : Clause604 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 278 := fun opp => cl592 opp arg0 arg1 arg5 arg6
  have u1 : ¬ P 276 := fun opp => cl593 opp arg0 arg1 arg5
  have u2 : P 277 := Classical.byContradiction fun opp => cl20 arg3 u1 opp u0 arg4
  have u3 : ¬ P 192 := fun opp => cl317 opp u2
  have u4 : ¬ P 190 := fun opp => cl445 arg2 opp u2
  exact cl15 u4 arg1 u3 arg0 arg5

private theorem rup605 (P : Nat → Prop)
    (cl324 : Clause324 P)
    (cl325 : Clause325 P)
    (cl479 : Clause479 P)
    (cl20 : Clause20 P) : Clause605 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 277 := fun opp => cl324 arg0 opp
  have u1 : ¬ P 278 := fun opp => cl325 arg0 opp
  have u2 : ¬ P 276 := fun opp => cl479 arg3 arg0 opp
  exact cl20 arg1 u2 u0 u1 arg2

private theorem rup606 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl561 : Clause561 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl396 : Clause396 P)
    (cl2 : Clause2 P)
    (cl522 : Clause522 P)
    (cl590 : Clause590 P)
    (cl605 : Clause605 P)
    (cl228 : Clause228 P)
    (cl227 : Clause227 P)
    (cl580 : Clause580 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl226 : Clause226 P)
    (cl308 : Clause308 P)
    (cl484 : Clause484 P)
    (cl481 : Clause481 P)
    (cl565 : Clause565 P)
    (cl604 : Clause604 P)
    (cl274 : Clause274 P)
    (cl278 : Clause278 P)
    (cl454 : Clause454 P)
    (cl20 : Clause20 P)
    (cl199 : Clause199 P)
    (cl209 : Clause209 P)
    (cl21 : Clause21 P)
    (cl498 : Clause498 P)
    (cl19 : Clause19 P)
    (cl279 : Clause279 P)
    (cl451 : Clause451 P)
    (cl450 : Clause450 P)
    (cl10 : Clause10 P) : Clause606 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 274 := fun opp => cl177 opp
  have u4 : ¬ P 273 := fun opp => cl176 opp
  have u5 : ¬ P 270 := fun opp => cl158 opp
  have u6 : ¬ P 269 := fun opp => cl157 opp
  have u7 : ¬ P 266 := fun opp => cl156 opp
  have u8 : ¬ P 265 := fun opp => cl155 opp
  have u9 : ¬ P 262 := fun opp => cl138 opp
  have u10 : ¬ P 261 := fun opp => cl137 opp
  have u11 : ¬ P 260 := fun opp => cl136 opp
  have u12 : ¬ P 259 := fun opp => cl135 opp
  have u13 : ¬ P 258 := fun opp => cl134 opp
  have u14 : ¬ P 257 := fun opp => cl133 opp
  have u15 : ¬ P 256 := fun opp => cl132 opp
  have u16 : ¬ P 255 := fun opp => cl131 opp
  have u17 : ¬ P 109 := fun opp => cl57 opp
  have u18 : ¬ P 108 := fun opp => cl56 opp
  have u19 : ¬ P 105 := fun opp => cl55 opp
  have u20 : ¬ P 104 := fun opp => cl54 opp
  have u21 : ¬ P 101 := fun opp => cl53 opp
  have u22 : ¬ P 100 := fun opp => cl52 opp
  have u23 : ¬ P 97 := fun opp => cl51 opp
  have u24 : ¬ P 96 := fun opp => cl50 opp
  have u25 : ¬ P 95 := fun opp => cl49 opp
  have u26 : ¬ P 94 := fun opp => cl48 opp
  have u27 : ¬ P 93 := fun opp => cl47 opp
  have u28 : ¬ P 92 := fun opp => cl46 opp
  have u29 : ¬ P 91 := fun opp => cl45 opp
  have u30 : ¬ P 90 := fun opp => cl44 opp
  have u31 : ¬ P 14 := fun opp => cl185 opp arg5
  have u32 : ¬ P 6 := fun opp => cl524 opp u31
  have u33 : P 11 := Classical.byContradiction fun opp => cl585 opp arg5
  have u34 : ¬ P 8 := fun opp => cl382 opp u33
  have u35 : ¬ P 5 := fun opp => cl396 opp arg4
  have u36 : P 7 := Classical.byContradiction fun opp => cl2 u35 u32 opp u34 u1
  have u37 : P 0 := Classical.byContradiction fun opp => cl522 u32 opp u0 u35 u1
  have u38 : ¬ P 279 := fun opp => cl590 opp u37 arg5 arg6
  have u39 : ¬ P 193 := fun opp => cl605 opp arg2 u38 u36
  have u40 : ¬ P 89 := fun opp => cl228 u36 opp
  have u41 : ¬ P 88 := fun opp => cl227 u36 opp
  have u42 : ¬ P 194 := fun opp => cl580 opp arg5 arg6
  have u43 : ¬ P 107 := fun opp => cl213 arg5 opp
  have u44 : ¬ P 103 := fun opp => cl211 arg5 opp
  have u45 : ¬ P 87 := fun opp => cl226 opp arg6
  have u46 : ¬ P 83 := fun opp => cl308 arg0 opp
  have u47 : ¬ P 268 := fun opp => cl484 arg0 arg6 opp
  have u48 : ¬ P 272 := fun opp => cl481 arg0 arg6 opp
  have u49 : ¬ P 267 := fun opp => cl565 opp u40 u41 u33 u46 arg5 u45
  have u50 : P 191 := Classical.byContradiction fun opp => cl604 u39 opp arg0 arg2 u38 u42 arg5
  have u51 : ¬ P 281 := fun opp => cl274 u50 opp
  have u52 : ¬ P 276 := fun opp => cl278 u50 opp
  have u53 : ¬ P 278 := fun opp => cl454 arg5 u50 opp
  have u54 : P 277 := Classical.byContradiction fun opp => cl20 arg2 u52 opp u53 u38
  have u55 : ¬ P 282 := fun opp => cl199 u54 opp
  have u56 : ¬ P 99 := fun opp => cl209 opp u54
  have u57 : P 280 := Classical.byContradiction fun opp => cl21 opp u51 u55 arg1 u2
  have u58 : ¬ P 264 := fun opp => cl498 arg5 arg6 opp u57
  have u59 : P 263 := Classical.byContradiction fun opp => cl19 u16 u15 u14 u13 u12 u11 u10 u9 opp u58 u8 u7 u49 u47 u6 u5 arg3 u48 u4 u3
  have u60 : ¬ P 98 := fun opp => cl279 opp u59
  have u61 : ¬ P 106 := fun opp => cl451 u33 opp u59
  have u62 : ¬ P 102 := fun opp => cl450 arg4 opp u59
  exact cl10 u30 u29 u28 u27 u26 u25 u24 u23 u60 u56 u22 u21 u62 u44 u20 u19 u61 u43 u18 u17

private theorem rup607 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl208 : Clause208 P)
    (cl215 : Clause215 P)
    (cl8 : Clause8 P) : Clause607 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 58 := fun opp => cl208 opp arg0
  have u17 : ¬ P 62 := fun opp => cl215 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 u15 u5 u4 u17 u14 u3 u2 arg2 arg1 u1 u0

private theorem rup608 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl212 : Clause212 P)
    (cl320 : Clause320 P)
    (cl8 : Clause8 P) : Clause608 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 58 := fun opp => cl212 opp arg0
  have u17 : ¬ P 62 := fun opp => cl320 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 u15 u5 u4 u17 u14 u3 u2 arg2 arg1 u1 u0

private theorem rup609 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl210 : Clause210 P)
    (cl216 : Clause216 P)
    (cl8 : Clause8 P) : Clause609 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 58 := fun opp => cl210 opp arg0
  have u17 : ¬ P 62 := fun opp => cl216 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 u15 u5 u4 u17 u14 u3 u2 arg2 arg1 u1 u0

private theorem rup610 (P : Nat → Prop)
    (cl278 : Clause278 P)
    (cl454 : Clause454 P)
    (cl20 : Clause20 P) : Clause610 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 276 := fun opp => cl278 arg0 opp
  have u1 : ¬ P 278 := fun opp => cl454 arg4 arg0 opp
  exact cl20 arg2 u0 arg1 u1 arg3

private theorem rup611 (P : Nat → Prop)
    (cl610 : Clause610 P)
    (cl592 : Clause592 P)
    (cl593 : Clause593 P)
    (cl20 : Clause20 P) : Clause611 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 191 := fun opp => cl610 opp arg0 arg2 arg3 arg5
  have u1 : ¬ P 278 := fun opp => cl592 opp arg1 u0 arg4 arg5
  have u2 : ¬ P 276 := fun opp => cl593 opp arg1 u0 arg4
  exact cl20 arg2 u2 arg0 u1 arg3

private theorem rup612 (P : Nat → Prop)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl213 : Clause213 P)
    (cl211 : Clause211 P)
    (cl607 : Clause607 P)
    (cl608 : Clause608 P)
    (cl609 : Clause609 P)
    (cl10 : Clause10 P) : Clause612 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 109 := fun opp => cl57 opp
  have u1 : ¬ P 108 := fun opp => cl56 opp
  have u2 : ¬ P 105 := fun opp => cl55 opp
  have u3 : ¬ P 104 := fun opp => cl54 opp
  have u4 : ¬ P 101 := fun opp => cl53 opp
  have u5 : ¬ P 100 := fun opp => cl52 opp
  have u6 : ¬ P 97 := fun opp => cl51 opp
  have u7 : ¬ P 96 := fun opp => cl50 opp
  have u8 : ¬ P 95 := fun opp => cl49 opp
  have u9 : ¬ P 94 := fun opp => cl48 opp
  have u10 : ¬ P 93 := fun opp => cl47 opp
  have u11 : ¬ P 92 := fun opp => cl46 opp
  have u12 : ¬ P 91 := fun opp => cl45 opp
  have u13 : ¬ P 90 := fun opp => cl44 opp
  have u14 : ¬ P 107 := fun opp => cl213 arg3 opp
  have u15 : ¬ P 103 := fun opp => cl211 arg3 opp
  have u16 : ¬ P 98 := fun opp => cl607 opp arg0 arg2 arg3
  have u17 : ¬ P 106 := fun opp => cl608 opp arg0 arg2 arg3
  have u18 : ¬ P 102 := fun opp => cl609 opp arg0 arg2 arg3
  exact cl10 u13 u12 u11 u10 u9 u8 u7 u6 u16 arg1 u5 u4 u18 u15 u3 u2 u17 u14 u1 u0

private theorem rup613 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl583 : Clause583 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl396 : Clause396 P)
    (cl522 : Clause522 P)
    (cl590 : Clause590 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl2 : Clause2 P)
    (cl580 : Clause580 P)
    (cl605 : Clause605 P)
    (cl611 : Clause611 P)
    (cl209 : Clause209 P)
    (cl595 : Clause595 P)
    (cl612 : Clause612 P)
    (cl606 : Clause606 P)
    (cl604 : Clause604 P)
    (cl449 : Clause449 P) : Clause613 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 4 := fun opp => cl583 opp
  have u2 : ¬ P 14 := fun opp => cl185 opp arg3
  have u3 : ¬ P 6 := fun opp => cl524 opp u2
  have u4 : ¬ P 5 := fun opp => cl396 opp arg2
  have u5 : P 0 := Classical.byContradiction fun opp => cl522 u3 opp u1 u4 u0
  have u6 : ¬ P 279 := fun opp => cl590 opp u5 arg3 arg4
  have u7 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u8 : ¬ P 8 := fun opp => cl382 opp u7
  have u9 : P 7 := Classical.byContradiction fun opp => cl2 u4 u3 opp u8 u0
  have u10 : ¬ P 194 := fun opp => cl580 opp arg3 arg4
  have u11 : ¬ P 193 := fun opp => cl605 opp arg0 u6 u9
  have u12 : P 277 := Classical.byContradiction fun opp => cl611 opp u11 arg0 u6 u10 arg3
  have u13 : ¬ P 99 := fun opp => cl209 opp u12
  have u14 : ¬ P 271 := fun opp => cl595 opp u13 arg3
  have u15 : P 67 := Classical.byContradiction fun opp => cl612 opp u13 arg1 arg3
  have u16 : P 283 := Classical.byContradiction fun opp => cl606 u15 opp arg0 u14 arg2 arg3 arg4
  have u17 : P 191 := Classical.byContradiction fun opp => cl604 u11 opp u15 arg0 u6 u10 arg3
  exact cl449 arg4 u17 u16

private theorem rup614 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl356 : Clause356 P)
    (cl270 : Clause270 P)
    (cl186 : Clause186 P)
    (cl199 : Clause199 P)
    (cl459 : Clause459 P)
    (cl564 : Clause564 P)
    (cl11 : Clause11 P)
    (cl449 : Clause449 P) : Clause614 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 126 := fun opp => cl356 opp arg1
  have u15 : ¬ P 122 := fun opp => cl270 opp arg1
  have u16 : ¬ P 118 := fun opp => cl186 opp arg1
  have u17 : ¬ P 282 := fun opp => cl199 arg0 opp
  have u18 : ¬ P 127 := fun opp => cl459 opp arg1 arg0
  have u19 : P 283 := Classical.byContradiction fun opp => cl564 arg2 u17 opp
  have u20 : P 123 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u16 arg3 u5 u4 u15 opp u3 u2 u14 u18 u1 u0
  exact cl449 u20 arg1 u19

private theorem rup615 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl226 : Clause226 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl308 : Clause308 P)
    (cl484 : Clause484 P)
    (cl481 : Clause481 P)
    (cl577 : Clause577 P)
    (cl2 : Clause2 P)
    (cl227 : Clause227 P)
    (cl228 : Clause228 P)
    (cl586 : Clause586 P)
    (cl565 : Clause565 P)
    (cl19 : Clause19 P) : Clause615 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 274 := fun opp => cl177 opp
  have u3 : ¬ P 273 := fun opp => cl176 opp
  have u4 : ¬ P 270 := fun opp => cl158 opp
  have u5 : ¬ P 269 := fun opp => cl157 opp
  have u6 : ¬ P 266 := fun opp => cl156 opp
  have u7 : ¬ P 265 := fun opp => cl155 opp
  have u8 : ¬ P 262 := fun opp => cl138 opp
  have u9 : ¬ P 261 := fun opp => cl137 opp
  have u10 : ¬ P 260 := fun opp => cl136 opp
  have u11 : ¬ P 259 := fun opp => cl135 opp
  have u12 : ¬ P 258 := fun opp => cl134 opp
  have u13 : ¬ P 257 := fun opp => cl133 opp
  have u14 : ¬ P 256 := fun opp => cl132 opp
  have u15 : ¬ P 255 := fun opp => cl131 opp
  have u16 : ¬ P 87 := fun opp => cl226 opp arg3
  have u17 : P 11 := Classical.byContradiction fun opp => cl585 opp arg5
  have u18 : ¬ P 8 := fun opp => cl382 opp u17
  have u19 : ¬ P 14 := fun opp => cl185 opp arg5
  have u20 : ¬ P 6 := fun opp => cl524 opp u19
  have u21 : ¬ P 83 := fun opp => cl308 arg0 opp
  have u22 : ¬ P 268 := fun opp => cl484 arg0 arg3 opp
  have u23 : ¬ P 272 := fun opp => cl481 arg0 arg3 opp
  have u24 : ¬ P 5 := fun opp => cl577 opp arg4 arg1 u17 u0 u23 u22 u21 arg5 u16
  have u25 : P 7 := Classical.byContradiction fun opp => cl2 u24 u20 opp u18 u1
  have u26 : ¬ P 88 := fun opp => cl227 u25 opp
  have u27 : ¬ P 89 := fun opp => cl228 u25 opp
  have u28 : ¬ P 263 := fun opp => cl586 opp arg2 u25 arg5 arg3
  have u29 : ¬ P 267 := fun opp => cl565 opp u27 u26 u17 u21 arg5 u16
  exact cl19 u15 u14 u13 u12 u11 u10 u9 u8 u28 arg1 u7 u6 u29 u22 u5 u4 arg4 u23 u3 u2

private theorem rup616 (P : Nat → Prop)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl220 : Clause220 P)
    (cl221 : Clause221 P)
    (cl18 : Clause18 P) : Clause616 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6
  have u0 : ¬ P 250 := fun opp => cl162 opp
  have u1 : ¬ P 249 := fun opp => cl161 opp
  have u2 : ¬ P 246 := fun opp => cl160 opp
  have u3 : ¬ P 245 := fun opp => cl159 opp
  have u4 : ¬ P 239 := fun opp => cl169 opp
  have u5 : ¬ P 242 := fun opp => cl130 opp
  have u6 : ¬ P 241 := fun opp => cl129 opp
  have u7 : ¬ P 240 := fun opp => cl95 opp
  have u8 : ¬ P 238 := fun opp => cl94 opp
  have u9 : ¬ P 237 := fun opp => cl93 opp
  have u10 : ¬ P 236 := fun opp => cl92 opp
  have u11 : ¬ P 235 := fun opp => cl91 opp
  have u12 : ¬ P 253 := fun opp => cl220 arg0 opp
  have u13 : ¬ P 254 := fun opp => cl221 arg0 opp
  exact cl18 u11 u10 u9 u8 u4 u7 u6 u5 arg2 arg4 u3 u2 arg1 arg5 u1 u0 arg3 arg6 u12 u13

private theorem rup617 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl595 : Clause595 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl219 : Clause219 P)
    (cl354 : Clause354 P)
    (cl468 : Clause468 P)
    (cl500 : Clause500 P)
    (cl449 : Clause449 P)
    (cl564 : Clause564 P)
    (cl275 : Clause275 P)
    (cl615 : Clause615 P)
    (cl612 : Clause612 P)
    (cl218 : Clause218 P)
    (cl443 : Clause443 P)
    (cl444 : Clause444 P)
    (cl616 : Clause616 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl18 : Clause18 P) : Clause617 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 250 := fun opp => cl162 opp
  have u3 : ¬ P 249 := fun opp => cl161 opp
  have u4 : ¬ P 246 := fun opp => cl160 opp
  have u5 : ¬ P 245 := fun opp => cl159 opp
  have u6 : ¬ P 239 := fun opp => cl169 opp
  have u7 : ¬ P 242 := fun opp => cl130 opp
  have u8 : ¬ P 241 := fun opp => cl129 opp
  have u9 : ¬ P 240 := fun opp => cl95 opp
  have u10 : ¬ P 238 := fun opp => cl94 opp
  have u11 : ¬ P 237 := fun opp => cl93 opp
  have u12 : ¬ P 236 := fun opp => cl92 opp
  have u13 : ¬ P 235 := fun opp => cl91 opp
  have u14 : ¬ P 271 := fun opp => cl595 opp arg2 arg4
  have u15 : P 11 := Classical.byContradiction fun opp => cl585 opp arg4
  have u16 : ¬ P 18 := fun opp => cl538 opp u15
  have u17 : ¬ P 8 := fun opp => cl382 opp u15
  have u18 : ¬ P 14 := fun opp => cl185 opp arg4
  have u19 : ¬ P 6 := fun opp => cl524 opp u18
  have u20 : ¬ P 16 := fun opp => cl602 opp arg4
  have u21 : ¬ P 252 := fun opp => cl219 arg0 opp
  have u22 : ¬ P 248 := fun opp => cl354 arg0 opp
  have u23 : ¬ P 159 := fun opp => cl468 arg0 opp arg3
  have u24 : ¬ P 244 := fun opp => cl500 arg4 arg0 opp arg3
  have u25 : ¬ P 283 := fun opp => cl449 arg0 arg1 opp
  have u26 : P 282 := Classical.byContradiction fun opp => cl564 arg3 opp u25
  have u27 : ¬ P 264 := fun opp => cl275 opp u26
  have u28 : ¬ P 67 := fun opp => cl615 opp u27 u23 arg0 u14 arg4
  have u29 : P 66 := Classical.byContradiction fun opp => cl612 u28 arg2 opp arg4
  have u30 : ¬ P 251 := fun opp => cl218 u29 opp
  have u31 : ¬ P 243 := fun opp => cl443 u15 u29 opp
  have u32 : ¬ P 247 := fun opp => cl444 u15 u29 opp
  have u33 : ¬ P 15 := fun opp => cl616 opp u32 u31 u30 u24 u22 u21
  have u34 : P 17 := Classical.byContradiction fun opp => cl4 u33 u20 opp u16 u0
  have u35 : ¬ P 7 := fun opp => cl369 opp u34
  have u36 : P 5 := Classical.byContradiction fun opp => cl2 opp u19 u35 u17 u1
  have u37 : ¬ P 253 := fun opp => cl401 u36 opp
  have u38 : ¬ P 254 := fun opp => cl402 u36 opp
  exact cl18 u13 u12 u11 u10 u6 u9 u8 u7 u31 u24 u5 u4 u32 u22 u3 u2 u30 u21 u37 u38

private theorem rup618 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl256 : Clause256 P)
    (cl186 : Clause186 P)
    (cl270 : Clause270 P)
    (cl356 : Clause356 P)
    (cl617 : Clause617 P)
    (cl11 : Clause11 P)
    (cl458 : Clause458 P)
    (cl457 : Clause457 P)
    (cl564 : Clause564 P) : Clause618 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 119 := fun opp => cl256 arg3 opp
  have u15 : ¬ P 118 := fun opp => cl186 opp arg0
  have u16 : ¬ P 122 := fun opp => cl270 opp arg0
  have u17 : ¬ P 126 := fun opp => cl356 opp arg0
  have u18 : ¬ P 123 := fun opp => cl617 opp arg0 arg1 arg2 arg3
  have u19 : P 127 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u15 u14 u5 u4 u16 u18 u3 u2 u17 opp u1 u0
  have u20 : ¬ P 283 := fun opp => cl458 u19 arg0 opp
  have u21 : ¬ P 282 := fun opp => cl457 u19 arg0 opp
  exact cl564 arg2 u21 u20

private theorem rup619 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl196 : Clause196 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl256 : Clause256 P)
    (cl217 : Clause217 P)
    (cl232 : Clause232 P)
    (cl255 : Clause255 P)
    (cl318 : Clause318 P)
    (cl322 : Clause322 P)
    (cl352 : Clause352 P)
    (cl511 : Clause511 P)
    (cl11 : Clause11 P)
    (cl258 : Clause258 P)
    (cl458 : Clause458 P)
    (cl474 : Clause474 P)
    (cl612 : Clause612 P)
    (cl595 : Clause595 P)
    (cl218 : Clause218 P)
    (cl328 : Clause328 P)
    (cl443 : Clause443 P)
    (cl444 : Clause444 P)
    (cl465 : Clause465 P)
    (cl466 : Clause466 P)
    (cl15 : Clause15 P)
    (cl473 : Clause473 P)
    (cl19 : Clause19 P)
    (cl272 : Clause272 P)
    (cl616 : Clause616 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl18 : Clause18 P) : Clause619 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 274 := fun opp => cl177 opp
  have u15 : ¬ P 273 := fun opp => cl176 opp
  have u16 : ¬ P 270 := fun opp => cl158 opp
  have u17 : ¬ P 269 := fun opp => cl157 opp
  have u18 : ¬ P 266 := fun opp => cl156 opp
  have u19 : ¬ P 265 := fun opp => cl155 opp
  have u20 : ¬ P 262 := fun opp => cl138 opp
  have u21 : ¬ P 261 := fun opp => cl137 opp
  have u22 : ¬ P 260 := fun opp => cl136 opp
  have u23 : ¬ P 259 := fun opp => cl135 opp
  have u24 : ¬ P 258 := fun opp => cl134 opp
  have u25 : ¬ P 257 := fun opp => cl133 opp
  have u26 : ¬ P 256 := fun opp => cl132 opp
  have u27 : ¬ P 255 := fun opp => cl131 opp
  have u28 : ¬ P 19 := fun opp => cl582 opp
  have u29 : ¬ P 9 := fun opp => cl584 opp
  have u30 : ¬ P 250 := fun opp => cl162 opp
  have u31 : ¬ P 249 := fun opp => cl161 opp
  have u32 : ¬ P 246 := fun opp => cl160 opp
  have u33 : ¬ P 245 := fun opp => cl159 opp
  have u34 : ¬ P 239 := fun opp => cl169 opp
  have u35 : ¬ P 242 := fun opp => cl130 opp
  have u36 : ¬ P 241 := fun opp => cl129 opp
  have u37 : ¬ P 240 := fun opp => cl95 opp
  have u38 : ¬ P 238 := fun opp => cl94 opp
  have u39 : ¬ P 237 := fun opp => cl93 opp
  have u40 : ¬ P 236 := fun opp => cl92 opp
  have u41 : ¬ P 235 := fun opp => cl91 opp
  have u42 : ¬ P 190 := fun opp => cl196 opp arg2
  have u43 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u44 : ¬ P 18 := fun opp => cl538 opp u43
  have u45 : ¬ P 8 := fun opp => cl382 opp u43
  have u46 : ¬ P 14 := fun opp => cl185 opp arg3
  have u47 : ¬ P 6 := fun opp => cl524 opp u46
  have u48 : ¬ P 16 := fun opp => cl602 opp arg3
  have u49 : ¬ P 119 := fun opp => cl256 arg3 opp
  have u50 : ¬ P 248 := fun opp => cl217 opp arg0
  have u51 : ¬ P 126 := fun opp => cl232 opp arg0
  have u52 : ¬ P 118 := fun opp => cl255 opp arg0
  have u53 : ¬ P 268 := fun opp => cl318 opp arg0
  have u54 : ¬ P 193 := fun opp => cl322 opp arg0
  have u55 : ¬ P 122 := fun opp => cl352 opp arg0
  have u56 : ¬ P 252 := fun opp => cl511 opp u49 arg0 u51
  have u57 : P 127 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u52 u49 u5 u4 u55 arg1 u3 u2 u51 opp u1 u0
  have u58 : ¬ P 67 := fun opp => cl258 opp u57
  have u59 : ¬ P 191 := fun opp => cl458 u57 opp arg0
  have u60 : ¬ P 99 := fun opp => cl474 opp u57 arg2
  have u61 : P 66 := Classical.byContradiction fun opp => cl612 u58 u60 opp arg3
  have u62 : ¬ P 271 := fun opp => cl595 opp u60 arg3
  have u63 : ¬ P 251 := fun opp => cl218 u61 opp
  have u64 : ¬ P 194 := fun opp => cl328 u61 opp
  have u65 : ¬ P 243 := fun opp => cl443 u43 u61 opp
  have u66 : ¬ P 247 := fun opp => cl444 u43 u61 opp
  have u67 : ¬ P 263 := fun opp => cl465 u43 u61 opp
  have u68 : ¬ P 267 := fun opp => cl466 u43 u61 opp
  have u69 : P 192 := Classical.byContradiction fun opp => cl15 u42 u59 opp u54 u64
  have u70 : ¬ P 272 := fun opp => cl473 u69 opp arg0
  have u71 : P 264 := Classical.byContradiction fun opp => cl19 u27 u26 u25 u24 u23 u22 u21 u20 u67 opp u19 u18 u68 u53 u17 u16 u62 u70 u15 u14
  have u72 : ¬ P 244 := fun opp => cl272 opp u71
  have u73 : ¬ P 15 := fun opp => cl616 opp u66 u65 u63 u72 u50 u56
  have u74 : P 17 := Classical.byContradiction fun opp => cl4 u73 u48 opp u44 u28
  have u75 : ¬ P 7 := fun opp => cl369 opp u74
  have u76 : P 5 := Classical.byContradiction fun opp => cl2 opp u47 u75 u45 u29
  have u77 : ¬ P 253 := fun opp => cl401 u76 opp
  have u78 : ¬ P 254 := fun opp => cl402 u76 opp
  exact cl18 u41 u40 u39 u38 u34 u37 u36 u35 u65 u72 u33 u32 u66 u50 u31 u30 u63 u56 u77 u78

private theorem rup620 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl619 : Clause619 P)
    (cl564 : Clause564 P)
    (cl351 : Clause351 P)
    (cl350 : Clause350 P)
    (cl321 : Clause321 P)
    (cl302 : Clause302 P)
    (cl196 : Clause196 P)
    (cl256 : Clause256 P)
    (cl618 : Clause618 P)
    (cl15 : Clause15 P)
    (cl328 : Clause328 P)
    (cl334 : Clause334 P)
    (cl612 : Clause612 P)
    (cl11 : Clause11 P)
    (cl258 : Clause258 P) : Clause620 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 283 := fun opp => cl619 opp arg1 arg2 arg3
  have u15 : P 282 := Classical.byContradiction fun opp => cl564 arg2 opp u14
  have u16 : ¬ P 122 := fun opp => cl351 opp u15
  have u17 : ¬ P 118 := fun opp => cl350 opp u15
  have u18 : ¬ P 193 := fun opp => cl321 opp u15
  have u19 : ¬ P 192 := fun opp => cl302 opp u15
  have u20 : ¬ P 190 := fun opp => cl196 opp arg2
  have u21 : ¬ P 119 := fun opp => cl256 arg3 opp
  have u22 : ¬ P 191 := fun opp => cl618 opp arg0 arg2 arg3
  have u23 : P 194 := Classical.byContradiction fun opp => cl15 u20 u22 u19 u18 opp
  have u24 : ¬ P 66 := fun opp => cl328 opp u23
  have u25 : ¬ P 126 := fun opp => cl334 opp u23
  have u26 : P 67 := Classical.byContradiction fun opp => cl612 opp arg0 u24 arg3
  have u27 : P 127 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u17 u21 u5 u4 u16 arg1 u3 u2 u25 opp u1 u0
  exact cl258 u26 u27

private theorem rup621 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl196 : Clause196 P)
    (cl256 : Clause256 P)
    (cl619 : Clause619 P)
    (cl564 : Clause564 P)
    (cl302 : Clause302 P)
    (cl321 : Clause321 P)
    (cl350 : Clause350 P)
    (cl351 : Clause351 P)
    (cl620 : Clause620 P)
    (cl474 : Clause474 P)
    (cl11 : Clause11 P)
    (cl334 : Clause334 P)
    (cl356 : Clause356 P)
    (cl15 : Clause15 P) : Clause621 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 190 := fun opp => cl196 opp arg1
  have u15 : ¬ P 119 := fun opp => cl256 arg2 opp
  have u16 : ¬ P 283 := fun opp => cl619 opp arg0 arg1 arg2
  have u17 : P 282 := Classical.byContradiction fun opp => cl564 arg1 opp u16
  have u18 : ¬ P 192 := fun opp => cl302 opp u17
  have u19 : ¬ P 193 := fun opp => cl321 opp u17
  have u20 : ¬ P 118 := fun opp => cl350 opp u17
  have u21 : ¬ P 122 := fun opp => cl351 opp u17
  have u22 : P 99 := Classical.byContradiction fun opp => cl620 opp arg0 arg1 arg2
  have u23 : ¬ P 127 := fun opp => cl474 u22 opp arg1
  have u24 : P 126 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u20 u15 u5 u4 u21 arg0 u3 u2 opp u23 u1 u0
  have u25 : ¬ P 194 := fun opp => cl334 u24 opp
  have u26 : ¬ P 191 := fun opp => cl356 u24 opp
  exact cl15 u14 u26 u18 u19 u25

private theorem rup622 (P : Nat → Prop)
    (cl196 : Clause196 P)
    (cl232 : Clause232 P)
    (cl357 : Clause357 P)
    (cl564 : Clause564 P)
    (cl15 : Clause15 P)
    (cl321 : Clause321 P) : Clause622 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 190 := fun opp => cl196 opp arg3
  have u1 : ¬ P 283 := fun opp => cl232 arg0 opp
  have u2 : ¬ P 192 := fun opp => cl357 arg0 opp
  have u3 : P 282 := Classical.byContradiction fun opp => cl564 arg3 opp u1
  have u4 : P 193 := Classical.byContradiction fun opp => cl15 u0 arg1 u2 opp arg2
  exact cl321 u4 u3

private theorem rup623 (P : Nat → Prop)
    (cl321 : Clause321 P)
    (cl322 : Clause322 P)
    (cl564 : Clause564 P) : Clause623 P := by
  intro arg0 arg1
  have u0 : ¬ P 282 := fun opp => cl321 arg0 opp
  have u1 : ¬ P 283 := fun opp => cl322 arg0 opp
  exact cl564 arg1 u0 u1

private theorem rup624 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl292 : Clause292 P)
    (cl298 : Clause298 P)
    (cl8 : Clause8 P) : Clause624 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 58 := fun opp => cl292 opp arg0
  have u17 : ¬ P 62 := fun opp => cl298 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 u15 u5 u4 u17 u14 u3 u2 arg1 arg2 u1 u0

private theorem rup625 (P : Nat → Prop)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl291 : Clause291 P)
    (cl296 : Clause296 P)
    (cl13 : Clause13 P) : Clause625 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 169 := fun opp => cl147 opp
  have u1 : ¬ P 168 := fun opp => cl146 opp
  have u2 : ¬ P 161 := fun opp => cl145 opp
  have u3 : ¬ P 160 := fun opp => cl144 opp
  have u4 : ¬ P 155 := fun opp => cl178 opp
  have u5 : ¬ P 153 := fun opp => cl149 opp
  have u6 : ¬ P 157 := fun opp => cl143 opp
  have u7 : ¬ P 156 := fun opp => cl142 opp
  have u8 : ¬ P 152 := fun opp => cl148 opp
  have u9 : ¬ P 154 := fun opp => cl141 opp
  have u10 : ¬ P 151 := fun opp => cl140 opp
  have u11 : ¬ P 150 := fun opp => cl139 opp
  have u12 : ¬ P 165 := fun opp => cl295 arg5 opp
  have u13 : ¬ P 164 := fun opp => cl294 arg5 opp
  have u14 : ¬ P 158 := fun opp => cl291 arg0 opp
  have u15 : ¬ P 166 := fun opp => cl296 arg0 opp
  exact cl13 u11 u10 u8 u5 u9 u4 u7 u6 u14 arg2 u3 u2 arg1 arg4 u13 u12 u15 arg3 u1 u0

private theorem rup626 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl621 : Clause621 P)
    (cl468 : Clause468 P)
    (cl297 : Clause297 P)
    (cl293 : Clause293 P)
    (cl585 : Clause585 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl624 : Clause624 P)
    (cl625 : Clause625 P)
    (cl8 : Clause8 P)
    (cl412 : Clause412 P)
    (cl13 : Clause13 P)
    (cl464 : Clause464 P)
    (cl492 : Clause492 P)
    (cl522 : Clause522 P) : Clause626 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 169 := fun opp => cl147 opp
  have u15 : ¬ P 168 := fun opp => cl146 opp
  have u16 : ¬ P 161 := fun opp => cl145 opp
  have u17 : ¬ P 160 := fun opp => cl144 opp
  have u18 : ¬ P 155 := fun opp => cl178 opp
  have u19 : ¬ P 153 := fun opp => cl149 opp
  have u20 : ¬ P 157 := fun opp => cl143 opp
  have u21 : ¬ P 156 := fun opp => cl142 opp
  have u22 : ¬ P 152 := fun opp => cl148 opp
  have u23 : ¬ P 154 := fun opp => cl141 opp
  have u24 : ¬ P 151 := fun opp => cl140 opp
  have u25 : ¬ P 150 := fun opp => cl139 opp
  have u26 : ¬ P 4 := fun opp => cl583 opp
  have u27 : ¬ P 9 := fun opp => cl584 opp
  have u28 : P 123 := Classical.byContradiction fun opp => cl621 opp arg2 arg3
  have u29 : ¬ P 159 := fun opp => cl468 u28 opp arg2
  have u30 : ¬ P 167 := fun opp => cl297 u28 opp
  have u31 : ¬ P 163 := fun opp => cl293 u28 opp
  have u32 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u33 : ¬ P 165 := fun opp => cl295 u32 opp
  have u34 : ¬ P 164 := fun opp => cl294 u32 opp
  have u35 : ¬ P 14 := fun opp => cl185 opp arg3
  have u36 : ¬ P 6 := fun opp => cl524 opp u35
  have u37 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u38 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u39 : ¬ P 162 := fun opp => cl624 opp arg0 arg1 arg3
  have u40 : ¬ P 58 := fun opp => cl625 opp u39 u29 u30 u31 u32
  have u41 : P 62 := Classical.byContradiction fun opp => cl8 u13 u6 u12 u7 u11 u10 u9 u8 u40 u38 u5 u4 opp u37 u3 u2 arg0 arg1 u1 u0
  have u42 : ¬ P 166 := fun opp => cl412 u41 opp
  have u43 : P 158 := Classical.byContradiction fun opp => cl13 u25 u24 u22 u19 u23 u18 u21 u20 opp u29 u17 u16 u39 u31 u34 u33 u42 u30 u15 u14
  have u44 : ¬ P 0 := fun opp => cl464 opp u41 u43
  have u45 : ¬ P 5 := fun opp => cl492 opp u41 u43
  exact cl522 u36 u44 u26 u45 u27

private theorem rup627 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl621 : Clause621 P)
    (cl500 : Clause500 P)
    (cl354 : Clause354 P)
    (cl219 : Clause219 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl218 : Clause218 P)
    (cl443 : Clause443 P)
    (cl444 : Clause444 P)
    (cl616 : Clause616 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl18 : Clause18 P) : Clause627 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 250 := fun opp => cl162 opp
  have u3 : ¬ P 249 := fun opp => cl161 opp
  have u4 : ¬ P 246 := fun opp => cl160 opp
  have u5 : ¬ P 245 := fun opp => cl159 opp
  have u6 : ¬ P 239 := fun opp => cl169 opp
  have u7 : ¬ P 242 := fun opp => cl130 opp
  have u8 : ¬ P 241 := fun opp => cl129 opp
  have u9 : ¬ P 240 := fun opp => cl95 opp
  have u10 : ¬ P 238 := fun opp => cl94 opp
  have u11 : ¬ P 237 := fun opp => cl93 opp
  have u12 : ¬ P 236 := fun opp => cl92 opp
  have u13 : ¬ P 235 := fun opp => cl91 opp
  have u14 : P 123 := Classical.byContradiction fun opp => cl621 opp arg1 arg2
  have u15 : ¬ P 244 := fun opp => cl500 arg2 u14 opp arg1
  have u16 : ¬ P 248 := fun opp => cl354 u14 opp
  have u17 : ¬ P 252 := fun opp => cl219 u14 opp
  have u18 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u19 : ¬ P 18 := fun opp => cl538 opp u18
  have u20 : ¬ P 8 := fun opp => cl382 opp u18
  have u21 : ¬ P 14 := fun opp => cl185 opp arg2
  have u22 : ¬ P 6 := fun opp => cl524 opp u21
  have u23 : ¬ P 16 := fun opp => cl602 opp arg2
  have u24 : ¬ P 251 := fun opp => cl218 arg0 opp
  have u25 : ¬ P 243 := fun opp => cl443 u18 arg0 opp
  have u26 : ¬ P 247 := fun opp => cl444 u18 arg0 opp
  have u27 : ¬ P 15 := fun opp => cl616 opp u26 u25 u24 u15 u16 u17
  have u28 : P 17 := Classical.byContradiction fun opp => cl4 u27 u23 opp u19 u0
  have u29 : ¬ P 7 := fun opp => cl369 opp u28
  have u30 : P 5 := Classical.byContradiction fun opp => cl2 opp u22 u29 u20 u1
  have u31 : ¬ P 253 := fun opp => cl401 u30 opp
  have u32 : ¬ P 254 := fun opp => cl402 u30 opp
  exact cl18 u13 u12 u11 u10 u6 u9 u8 u7 u25 u15 u5 u4 u26 u16 u3 u2 u24 u17 u31 u32

private theorem rup628 (P : Nat → Prop)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl305 : Clause305 P)
    (cl315 : Clause315 P)
    (cl597 : Clause597 P)
    (cl13 : Clause13 P)
    (cl283 : Clause283 P)
    (cl284 : Clause284 P)
    (cl309 : Clause309 P)
    (cl562 : Clause562 P) : Clause628 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7 arg8 arg9 arg10
  have u0 : ¬ P 169 := fun opp => cl147 opp
  have u1 : ¬ P 168 := fun opp => cl146 opp
  have u2 : ¬ P 161 := fun opp => cl145 opp
  have u3 : ¬ P 160 := fun opp => cl144 opp
  have u4 : ¬ P 155 := fun opp => cl178 opp
  have u5 : ¬ P 153 := fun opp => cl149 opp
  have u6 : ¬ P 157 := fun opp => cl143 opp
  have u7 : ¬ P 156 := fun opp => cl142 opp
  have u8 : ¬ P 152 := fun opp => cl148 opp
  have u9 : ¬ P 154 := fun opp => cl141 opp
  have u10 : ¬ P 151 := fun opp => cl140 opp
  have u11 : ¬ P 150 := fun opp => cl139 opp
  have u12 : ¬ P 165 := fun opp => cl295 arg10 opp
  have u13 : ¬ P 164 := fun opp => cl294 arg10 opp
  have u14 : ¬ P 158 := fun opp => cl305 opp arg0
  have u15 : ¬ P 166 := fun opp => cl315 opp arg0
  have u16 : P 231 := Classical.byContradiction fun opp => cl597 arg0 opp arg1 arg5 arg8
  have u17 : P 162 := Classical.byContradiction fun opp => cl13 u11 u10 u8 u5 u9 u4 u7 u6 u14 arg4 u3 u2 opp arg7 u13 u12 u15 arg6 u1 u0
  have u18 : ¬ P 142 := fun opp => cl283 opp u16
  have u19 : ¬ P 146 := fun opp => cl284 opp u16
  have u20 : ¬ P 138 := fun opp => cl309 opp u17
  exact cl562 arg10 arg2 arg3 u18 u19 u20 arg9

private theorem rup629 (P : Nat → Prop)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl257 : Clause257 P)
    (cl295 : Clause295 P)
    (cl294 : Clause294 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl304 : Clause304 P)
    (cl361 : Clause361 P)
    (cl419 : Clause419 P)
    (cl497 : Clause497 P)
    (cl13 : Clause13 P)
    (cl12 : Clause12 P)
    (cl347 : Clause347 P) : Clause629 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5 arg6 arg7
  have u0 : ¬ P 169 := fun opp => cl147 opp
  have u1 : ¬ P 168 := fun opp => cl146 opp
  have u2 : ¬ P 161 := fun opp => cl145 opp
  have u3 : ¬ P 160 := fun opp => cl144 opp
  have u4 : ¬ P 155 := fun opp => cl178 opp
  have u5 : ¬ P 153 := fun opp => cl149 opp
  have u6 : ¬ P 157 := fun opp => cl143 opp
  have u7 : ¬ P 156 := fun opp => cl142 opp
  have u8 : ¬ P 152 := fun opp => cl148 opp
  have u9 : ¬ P 154 := fun opp => cl141 opp
  have u10 : ¬ P 151 := fun opp => cl140 opp
  have u11 : ¬ P 150 := fun opp => cl139 opp
  have u12 : ¬ P 149 := fun opp => cl124 opp
  have u13 : ¬ P 148 := fun opp => cl123 opp
  have u14 : ¬ P 141 := fun opp => cl117 opp
  have u15 : ¬ P 140 := fun opp => cl116 opp
  have u16 : ¬ P 137 := fun opp => cl115 opp
  have u17 : ¬ P 136 := fun opp => cl114 opp
  have u18 : ¬ P 135 := fun opp => cl113 opp
  have u19 : ¬ P 134 := fun opp => cl112 opp
  have u20 : ¬ P 133 := fun opp => cl111 opp
  have u21 : ¬ P 132 := fun opp => cl110 opp
  have u22 : ¬ P 131 := fun opp => cl109 opp
  have u23 : ¬ P 130 := fun opp => cl108 opp
  have u24 : ¬ P 147 := fun opp => cl257 arg2 opp
  have u25 : ¬ P 165 := fun opp => cl295 arg7 opp
  have u26 : ¬ P 164 := fun opp => cl294 arg7 opp
  have u27 : ¬ P 145 := fun opp => cl240 arg7 opp
  have u28 : ¬ P 144 := fun opp => cl239 arg7 opp
  have u29 : ¬ P 158 := fun opp => cl304 opp arg0
  have u30 : ¬ P 162 := fun opp => cl361 opp arg0
  have u31 : ¬ P 142 := fun opp => cl419 opp arg0
  have u32 : ¬ P 138 := fun opp => cl497 arg2 opp arg0
  have u33 : P 166 := Classical.byContradiction fun opp => cl13 u11 u10 u8 u5 u9 u4 u7 u6 u29 arg3 u3 u2 u30 arg5 u26 u25 opp arg4 u1 u0
  have u34 : P 146 := Classical.byContradiction fun opp => cl12 u23 u22 u21 u20 u19 u18 u17 u16 u32 arg1 u15 u14 u31 arg6 u28 u27 opp u24 u13 u12
  exact cl347 u34 u33

private theorem rup630 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl283 : Clause283 P)
    (cl409 : Clause409 P)
    (cl17 : Clause17 P) : Clause630 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 231 := fun opp => cl283 arg0 opp
  have u15 : ¬ P 227 := fun opp => cl409 arg0 opp
  exact cl17 u13 u12 u11 u10 u9 u6 u8 u7 arg1 arg2 u5 u4 u15 arg4 u3 u2 u14 arg3 u1 u0

private theorem rup631 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl585 : Clause585 P)
    (cl621 : Clause621 P)
    (cl238 : Clause238 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl468 : Clause468 P)
    (cl627 : Clause627 P)
    (cl626 : Clause626 P)
    (cl470 : Clause470 P)
    (cl595 : Clause595 P)
    (cl615 : Clause615 P)
    (cl452 : Clause452 P)
    (cl629 : Clause629 P)
    (cl275 : Clause275 P)
    (cl564 : Clause564 P)
    (cl418 : Clause418 P)
    (cl353 : Clause353 P)
    (cl206 : Clause206 P)
    (cl472 : Clause472 P)
    (cl257 : Clause257 P)
    (cl500 : Clause500 P)
    (cl455 : Clause455 P)
    (cl354 : Clause354 P)
    (cl277 : Clause277 P)
    (cl219 : Clause219 P)
    (cl203 : Clause203 P)
    (cl538 : Clause538 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl602 : Clause602 P)
    (cl396 : Clause396 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl551 : Clause551 P)
    (cl4 : Clause4 P)
    (cl242 : Clause242 P)
    (cl628 : Clause628 P)
    (cl18 : Clause18 P)
    (cl271 : Clause271 P)
    (cl344 : Clause344 P)
    (cl630 : Clause630 P)
    (cl12 : Clause12 P)
    (cl284 : Clause284 P)
    (cl490 : Clause490 P)
    (cl17 : Clause17 P) : Clause631 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 250 := fun opp => cl162 opp
  have u2 : ¬ P 249 := fun opp => cl161 opp
  have u3 : ¬ P 246 := fun opp => cl160 opp
  have u4 : ¬ P 245 := fun opp => cl159 opp
  have u5 : ¬ P 239 := fun opp => cl169 opp
  have u6 : ¬ P 242 := fun opp => cl130 opp
  have u7 : ¬ P 241 := fun opp => cl129 opp
  have u8 : ¬ P 240 := fun opp => cl95 opp
  have u9 : ¬ P 238 := fun opp => cl94 opp
  have u10 : ¬ P 237 := fun opp => cl93 opp
  have u11 : ¬ P 236 := fun opp => cl92 opp
  have u12 : ¬ P 235 := fun opp => cl91 opp
  have u13 : ¬ P 149 := fun opp => cl124 opp
  have u14 : ¬ P 148 := fun opp => cl123 opp
  have u15 : ¬ P 141 := fun opp => cl117 opp
  have u16 : ¬ P 140 := fun opp => cl116 opp
  have u17 : ¬ P 137 := fun opp => cl115 opp
  have u18 : ¬ P 136 := fun opp => cl114 opp
  have u19 : ¬ P 135 := fun opp => cl113 opp
  have u20 : ¬ P 134 := fun opp => cl112 opp
  have u21 : ¬ P 133 := fun opp => cl111 opp
  have u22 : ¬ P 132 := fun opp => cl110 opp
  have u23 : ¬ P 131 := fun opp => cl109 opp
  have u24 : ¬ P 130 := fun opp => cl108 opp
  have u25 : ¬ P 234 := fun opp => cl175 opp
  have u26 : ¬ P 233 := fun opp => cl174 opp
  have u27 : ¬ P 230 := fun opp => cl173 opp
  have u28 : ¬ P 229 := fun opp => cl154 opp
  have u29 : ¬ P 226 := fun opp => cl153 opp
  have u30 : ¬ P 225 := fun opp => cl152 opp
  have u31 : ¬ P 220 := fun opp => cl164 opp
  have u32 : ¬ P 222 := fun opp => cl128 opp
  have u33 : ¬ P 221 := fun opp => cl127 opp
  have u34 : ¬ P 219 := fun opp => cl122 opp
  have u35 : ¬ P 218 := fun opp => cl121 opp
  have u36 : ¬ P 217 := fun opp => cl120 opp
  have u37 : ¬ P 216 := fun opp => cl119 opp
  have u38 : ¬ P 215 := fun opp => cl118 opp
  have u39 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u40 : P 123 := Classical.byContradiction fun opp => cl621 opp arg1 arg2
  have u41 : ¬ P 143 := fun opp => cl238 u40 opp
  have u42 : ¬ P 163 := fun opp => cl293 u40 opp
  have u43 : ¬ P 167 := fun opp => cl297 u40 opp
  have u44 : ¬ P 159 := fun opp => cl468 u40 opp arg1
  have u45 : ¬ P 66 := fun opp => cl627 opp arg1 arg2
  have u46 : P 67 := Classical.byContradiction fun opp => cl626 u45 opp arg1 arg2
  have u47 : ¬ P 99 := fun opp => cl470 u46 opp arg1
  have u48 : ¬ P 271 := fun opp => cl595 opp u47 arg2
  have u49 : P 264 := Classical.byContradiction fun opp => cl615 u46 opp u44 u40 u48 arg2
  have u50 : ¬ P 139 := fun opp => cl452 arg2 opp u49
  have u51 : ¬ P 247 := fun opp => cl629 opp u50 u46 u44 u43 u42 u41 u39
  have u52 : ¬ P 282 := fun opp => cl275 u49 opp
  have u53 : P 283 := Classical.byContradiction fun opp => cl564 arg1 u52 opp
  have u54 : ¬ P 203 := fun opp => cl418 opp u53
  have u55 : ¬ P 207 := fun opp => cl353 opp u53
  have u56 : ¬ P 211 := fun opp => cl206 opp u53
  have u57 : ¬ P 212 := fun opp => cl472 opp u49 arg1
  have u58 : ¬ P 147 := fun opp => cl257 u46 opp
  have u59 : ¬ P 244 := fun opp => cl500 arg2 u40 opp arg1
  have u60 : ¬ P 232 := fun opp => cl455 arg2 u40 opp
  have u61 : ¬ P 248 := fun opp => cl354 u40 opp
  have u62 : ¬ P 228 := fun opp => cl277 u40 opp
  have u63 : ¬ P 252 := fun opp => cl219 u40 opp
  have u64 : ¬ P 208 := fun opp => cl203 u40 opp
  have u65 : ¬ P 18 := fun opp => cl538 opp u39
  have u66 : ¬ P 145 := fun opp => cl240 u39 opp
  have u67 : ¬ P 144 := fun opp => cl239 u39 opp
  have u68 : ¬ P 16 := fun opp => cl602 opp arg2
  have u69 : ¬ P 15 := fun opp => cl396 arg0 opp
  have u70 : ¬ P 253 := fun opp => cl401 arg0 opp
  have u71 : ¬ P 254 := fun opp => cl402 arg0 opp
  have u72 : P 204 := Classical.byContradiction fun opp => cl551 arg0 u57 u64 opp u54 u55 u56
  have u73 : P 17 := Classical.byContradiction fun opp => cl4 u69 u68 opp u65 u0
  have u74 : ¬ P 224 := fun opp => cl242 u72 opp
  have u75 : ¬ P 251 := fun opp => cl628 opp u74 u50 u58 u44 u60 u43 u42 u62 u41 u39
  have u76 : P 243 := Classical.byContradiction fun opp => cl18 u12 u11 u10 u9 u5 u8 u7 u6 opp u59 u4 u3 u51 u61 u2 u1 u75 u63 u70 u71
  have u77 : ¬ P 223 := fun opp => cl271 opp u76
  have u78 : ¬ P 138 := fun opp => cl344 opp u76
  have u79 : ¬ P 142 := fun opp => cl630 opp u77 u74 u60 u62
  have u80 : P 146 := Classical.byContradiction fun opp => cl12 u24 u23 u22 u21 u20 u19 u18 u17 u78 u50 u16 u15 u79 u41 u67 u66 opp u58 u14 u13
  have u81 : ¬ P 231 := fun opp => cl284 u80 opp
  have u82 : ¬ P 227 := fun opp => cl490 u73 u80 opp
  exact cl17 u38 u37 u36 u35 u34 u31 u33 u32 u77 u74 u30 u29 u82 u62 u28 u27 u81 u60 u26 u25

private theorem rup632 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl172 : Clause172 P)
    (cl171 : Clause171 P)
    (cl168 : Clause168 P)
    (cl167 : Clause167 P)
    (cl83 : Clause83 P)
    (cl82 : Clause82 P)
    (cl81 : Clause81 P)
    (cl80 : Clause80 P)
    (cl79 : Clause79 P)
    (cl78 : Clause78 P)
    (cl77 : Clause77 P)
    (cl76 : Clause76 P)
    (cl582 : Clause582 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl621 : Clause621 P)
    (cl203 : Clause203 P)
    (cl219 : Clause219 P)
    (cl238 : Clause238 P)
    (cl277 : Clause277 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl354 : Clause354 P)
    (cl455 : Clause455 P)
    (cl468 : Clause468 P)
    (cl500 : Clause500 P)
    (cl627 : Clause627 P)
    (cl626 : Clause626 P)
    (cl257 : Clause257 P)
    (cl470 : Clause470 P)
    (cl595 : Clause595 P)
    (cl615 : Clause615 P)
    (cl275 : Clause275 P)
    (cl472 : Clause472 P)
    (cl452 : Clause452 P)
    (cl564 : Clause564 P)
    (cl206 : Clause206 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl629 : Clause629 P)
    (cl631 : Clause631 P)
    (cl522 : Clause522 P)
    (cl2 : Clause2 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl369 : Clause369 P)
    (cl16 : Clause16 P)
    (cl4 : Clause4 P)
    (cl242 : Clause242 P)
    (cl220 : Clause220 P)
    (cl221 : Clause221 P)
    (cl594 : Clause594 P)
    (cl596 : Clause596 P)
    (cl628 : Clause628 P)
    (cl12 : Clause12 P)
    (cl18 : Clause18 P)
    (cl284 : Clause284 P)
    (cl601 : Clause601 P)
    (cl271 : Clause271 P)
    (cl17 : Clause17 P) : Clause632 P := by
  intro arg0 arg1
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 214 := fun opp => cl172 opp
  have u3 : ¬ P 213 := fun opp => cl171 opp
  have u4 : ¬ P 206 := fun opp => cl168 opp
  have u5 : ¬ P 205 := fun opp => cl167 opp
  have u6 : ¬ P 202 := fun opp => cl83 opp
  have u7 : ¬ P 201 := fun opp => cl82 opp
  have u8 : ¬ P 200 := fun opp => cl81 opp
  have u9 : ¬ P 199 := fun opp => cl80 opp
  have u10 : ¬ P 198 := fun opp => cl79 opp
  have u11 : ¬ P 197 := fun opp => cl78 opp
  have u12 : ¬ P 196 := fun opp => cl77 opp
  have u13 : ¬ P 195 := fun opp => cl76 opp
  have u14 : ¬ P 19 := fun opp => cl582 opp
  have u15 : ¬ P 149 := fun opp => cl124 opp
  have u16 : ¬ P 148 := fun opp => cl123 opp
  have u17 : ¬ P 141 := fun opp => cl117 opp
  have u18 : ¬ P 140 := fun opp => cl116 opp
  have u19 : ¬ P 137 := fun opp => cl115 opp
  have u20 : ¬ P 136 := fun opp => cl114 opp
  have u21 : ¬ P 135 := fun opp => cl113 opp
  have u22 : ¬ P 134 := fun opp => cl112 opp
  have u23 : ¬ P 133 := fun opp => cl111 opp
  have u24 : ¬ P 132 := fun opp => cl110 opp
  have u25 : ¬ P 131 := fun opp => cl109 opp
  have u26 : ¬ P 130 := fun opp => cl108 opp
  have u27 : ¬ P 250 := fun opp => cl162 opp
  have u28 : ¬ P 249 := fun opp => cl161 opp
  have u29 : ¬ P 246 := fun opp => cl160 opp
  have u30 : ¬ P 245 := fun opp => cl159 opp
  have u31 : ¬ P 239 := fun opp => cl169 opp
  have u32 : ¬ P 242 := fun opp => cl130 opp
  have u33 : ¬ P 241 := fun opp => cl129 opp
  have u34 : ¬ P 240 := fun opp => cl95 opp
  have u35 : ¬ P 238 := fun opp => cl94 opp
  have u36 : ¬ P 237 := fun opp => cl93 opp
  have u37 : ¬ P 236 := fun opp => cl92 opp
  have u38 : ¬ P 235 := fun opp => cl91 opp
  have u39 : ¬ P 234 := fun opp => cl175 opp
  have u40 : ¬ P 233 := fun opp => cl174 opp
  have u41 : ¬ P 230 := fun opp => cl173 opp
  have u42 : ¬ P 229 := fun opp => cl154 opp
  have u43 : ¬ P 226 := fun opp => cl153 opp
  have u44 : ¬ P 225 := fun opp => cl152 opp
  have u45 : ¬ P 220 := fun opp => cl164 opp
  have u46 : ¬ P 222 := fun opp => cl128 opp
  have u47 : ¬ P 221 := fun opp => cl127 opp
  have u48 : ¬ P 219 := fun opp => cl122 opp
  have u49 : ¬ P 218 := fun opp => cl121 opp
  have u50 : ¬ P 217 := fun opp => cl120 opp
  have u51 : ¬ P 216 := fun opp => cl119 opp
  have u52 : ¬ P 215 := fun opp => cl118 opp
  have u53 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u54 : ¬ P 18 := fun opp => cl538 opp u53
  have u55 : ¬ P 8 := fun opp => cl382 opp u53
  have u56 : ¬ P 145 := fun opp => cl240 u53 opp
  have u57 : ¬ P 144 := fun opp => cl239 u53 opp
  have u58 : ¬ P 14 := fun opp => cl185 opp arg1
  have u59 : ¬ P 6 := fun opp => cl524 opp u58
  have u60 : ¬ P 16 := fun opp => cl602 opp arg1
  have u61 : P 123 := Classical.byContradiction fun opp => cl621 opp arg0 arg1
  have u62 : ¬ P 208 := fun opp => cl203 u61 opp
  have u63 : ¬ P 252 := fun opp => cl219 u61 opp
  have u64 : ¬ P 143 := fun opp => cl238 u61 opp
  have u65 : ¬ P 228 := fun opp => cl277 u61 opp
  have u66 : ¬ P 163 := fun opp => cl293 u61 opp
  have u67 : ¬ P 167 := fun opp => cl297 u61 opp
  have u68 : ¬ P 248 := fun opp => cl354 u61 opp
  have u69 : ¬ P 232 := fun opp => cl455 arg1 u61 opp
  have u70 : ¬ P 159 := fun opp => cl468 u61 opp arg0
  have u71 : ¬ P 244 := fun opp => cl500 arg1 u61 opp arg0
  have u72 : ¬ P 66 := fun opp => cl627 opp arg0 arg1
  have u73 : P 67 := Classical.byContradiction fun opp => cl626 u72 opp arg0 arg1
  have u74 : ¬ P 147 := fun opp => cl257 u73 opp
  have u75 : ¬ P 99 := fun opp => cl470 u73 opp arg0
  have u76 : ¬ P 271 := fun opp => cl595 opp u75 arg1
  have u77 : P 264 := Classical.byContradiction fun opp => cl615 u73 opp u70 u61 u76 arg1
  have u78 : ¬ P 282 := fun opp => cl275 u77 opp
  have u79 : ¬ P 212 := fun opp => cl472 opp u77 arg0
  have u80 : ¬ P 139 := fun opp => cl452 arg1 opp u77
  have u81 : P 283 := Classical.byContradiction fun opp => cl564 arg0 u78 opp
  have u82 : ¬ P 211 := fun opp => cl206 opp u81
  have u83 : ¬ P 207 := fun opp => cl353 opp u81
  have u84 : ¬ P 203 := fun opp => cl418 opp u81
  have u85 : ¬ P 247 := fun opp => cl629 opp u80 u73 u70 u67 u66 u64 u53
  have u86 : ¬ P 5 := fun opp => cl631 opp arg0 arg1
  have u87 : P 0 := Classical.byContradiction fun opp => cl522 u59 opp u0 u86 u1
  have u88 : P 7 := Classical.byContradiction fun opp => cl2 u86 u59 opp u55 u1
  have u89 : ¬ P 209 := fun opp => cl204 u87 opp
  have u90 : ¬ P 210 := fun opp => cl205 u87 opp
  have u91 : ¬ P 17 := fun opp => cl369 u88 opp
  have u92 : P 204 := Classical.byContradiction fun opp => cl16 u13 u12 u11 u10 u9 u8 u7 u6 u84 opp u5 u4 u83 u62 u89 u90 u82 u79 u3 u2
  have u93 : P 15 := Classical.byContradiction fun opp => cl4 opp u60 u91 u54 u14
  have u94 : ¬ P 224 := fun opp => cl242 u92 opp
  have u95 : ¬ P 253 := fun opp => cl220 u93 opp
  have u96 : ¬ P 254 := fun opp => cl221 u93 opp
  have u97 : ¬ P 138 := fun opp => cl594 opp u73 arg0 u93 arg1 u61
  have u98 : ¬ P 142 := fun opp => cl596 opp u94 u71 u93 u69 u61
  have u99 : ¬ P 251 := fun opp => cl628 opp u94 u80 u74 u70 u69 u67 u66 u65 u64 u53
  have u100 : P 146 := Classical.byContradiction fun opp => cl12 u26 u25 u24 u23 u22 u21 u20 u19 u97 u80 u18 u17 u98 u64 u57 u56 opp u74 u16 u15
  have u101 : P 243 := Classical.byContradiction fun opp => cl18 u38 u37 u36 u35 u31 u34 u33 u32 opp u71 u30 u29 u85 u68 u28 u27 u99 u63 u95 u96
  have u102 : ¬ P 231 := fun opp => cl284 u100 opp
  have u103 : ¬ P 227 := fun opp => cl601 u93 arg0 u92 opp u100 u101 arg1 u61
  have u104 : ¬ P 223 := fun opp => cl271 opp u101
  exact cl17 u52 u51 u50 u49 u48 u45 u47 u46 u104 u94 u44 u43 u103 u65 u42 u41 u102 u69 u40 u39

private theorem rup633 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl333 : Clause333 P)
    (cl250 : Clause250 P)
    (cl632 : Clause632 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl256 : Clause256 P)
    (cl396 : Clause396 P)
    (cl613 : Clause613 P)
    (cl2 : Clause2 P)
    (cl605 : Clause605 P)
    (cl611 : Clause611 P)
    (cl200 : Clause200 P)
    (cl209 : Clause209 P)
    (cl421 : Clause421 P)
    (cl612 : Clause612 P)
    (cl258 : Clause258 P)
    (cl604 : Clause604 P)
    (cl11 : Clause11 P)
    (cl356 : Clause356 P) : Clause633 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 129 := fun opp => cl41 opp
  have u2 : ¬ P 128 := fun opp => cl40 opp
  have u3 : ¬ P 125 := fun opp => cl107 opp
  have u4 : ¬ P 124 := fun opp => cl106 opp
  have u5 : ¬ P 121 := fun opp => cl39 opp
  have u6 : ¬ P 120 := fun opp => cl38 opp
  have u7 : ¬ P 117 := fun opp => cl37 opp
  have u8 : ¬ P 116 := fun opp => cl36 opp
  have u9 : ¬ P 115 := fun opp => cl35 opp
  have u10 : ¬ P 114 := fun opp => cl34 opp
  have u11 : ¬ P 113 := fun opp => cl33 opp
  have u12 : ¬ P 112 := fun opp => cl32 opp
  have u13 : ¬ P 111 := fun opp => cl31 opp
  have u14 : ¬ P 110 := fun opp => cl30 opp
  have u15 : ¬ P 194 := fun opp => cl333 arg1 opp
  have u16 : ¬ P 279 := fun opp => cl250 arg1 opp
  have u17 : ¬ P 275 := fun opp => cl632 opp arg3
  have u18 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u19 : ¬ P 8 := fun opp => cl382 opp u18
  have u20 : ¬ P 14 := fun opp => cl185 opp arg3
  have u21 : ¬ P 6 := fun opp => cl524 opp u20
  have u22 : ¬ P 119 := fun opp => cl256 arg3 opp
  have u23 : ¬ P 5 := fun opp => cl396 opp arg0
  have u24 : ¬ P 123 := fun opp => cl613 u17 arg2 arg0 arg3 opp
  have u25 : P 7 := Classical.byContradiction fun opp => cl2 u23 u21 opp u19 u0
  have u26 : ¬ P 193 := fun opp => cl605 opp u17 u16 u25
  have u27 : P 277 := Classical.byContradiction fun opp => cl611 opp u26 u17 u16 u15 arg3
  have u28 : ¬ P 122 := fun opp => cl200 opp u27
  have u29 : ¬ P 99 := fun opp => cl209 opp u27
  have u30 : ¬ P 118 := fun opp => cl421 opp u27
  have u31 : P 67 := Classical.byContradiction fun opp => cl612 opp u29 arg2 arg3
  have u32 : ¬ P 127 := fun opp => cl258 u31 opp
  have u33 : P 191 := Classical.byContradiction fun opp => cl604 u26 opp u31 u17 u16 u15 arg3
  have u34 : P 126 := Classical.byContradiction fun opp => cl11 u14 u13 u12 u11 u10 u9 u8 u7 u30 u22 u6 u5 u28 u24 u4 u3 opp u32 u2 u1
  exact cl356 u34 u33

private theorem rup634 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl258 : Clause258 P)
    (cl333 : Clause333 P)
    (cl250 : Clause250 P)
    (cl632 : Clause632 P)
    (cl256 : Clause256 P)
    (cl611 : Clause611 P)
    (cl604 : Clause604 P)
    (cl200 : Clause200 P)
    (cl421 : Clause421 P)
    (cl356 : Clause356 P)
    (cl11 : Clause11 P) : Clause634 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 127 := fun opp => cl258 arg1 opp
  have u15 : ¬ P 194 := fun opp => cl333 arg3 opp
  have u16 : ¬ P 279 := fun opp => cl250 arg3 opp
  have u17 : ¬ P 275 := fun opp => cl632 opp arg4
  have u18 : ¬ P 119 := fun opp => cl256 arg4 opp
  have u19 : P 277 := Classical.byContradiction fun opp => cl611 opp arg0 u17 u16 u15 arg4
  have u20 : P 191 := Classical.byContradiction fun opp => cl604 arg0 opp arg1 u17 u16 u15 arg4
  have u21 : ¬ P 122 := fun opp => cl200 opp u19
  have u22 : ¬ P 118 := fun opp => cl421 opp u19
  have u23 : ¬ P 126 := fun opp => cl356 opp u20
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u22 u18 u5 u4 u21 arg2 u3 u2 u23 u14 u1 u0

private theorem rup635 (P : Nat → Prop)
    (cl324 : Clause324 P)
    (cl325 : Clause325 P)
    (cl494 : Clause494 P)
    (cl20 : Clause20 P) : Clause635 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 277 := fun opp => cl324 arg0 opp
  have u1 : ¬ P 278 := fun opp => cl325 arg0 opp
  have u2 : ¬ P 276 := fun opp => cl494 arg1 arg0 opp
  exact cl20 arg3 u2 u0 u1 arg2

private theorem rup636 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl582 : Clause582 P)
    (cl561 : Clause561 P)
    (cl632 : Clause632 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl250 : Clause250 P)
    (cl333 : Clause333 P)
    (cl633 : Clause633 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl635 : Clause635 P)
    (cl611 : Clause611 P)
    (cl199 : Clause199 P)
    (cl209 : Clause209 P)
    (cl612 : Clause612 P)
    (cl595 : Clause595 P)
    (cl308 : Clause308 P)
    (cl634 : Clause634 P)
    (cl604 : Clause604 P)
    (cl226 : Clause226 P)
    (cl499 : Clause499 P)
    (cl484 : Clause484 P)
    (cl274 : Clause274 P)
    (cl449 : Clause449 P)
    (cl577 : Clause577 P)
    (cl21 : Clause21 P)
    (cl498 : Clause498 P) : Clause636 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 19 := fun opp => cl582 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 275 := fun opp => cl632 opp arg2
  have u4 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u5 : ¬ P 18 := fun opp => cl538 opp u4
  have u6 : ¬ P 8 := fun opp => cl382 opp u4
  have u7 : ¬ P 14 := fun opp => cl185 opp arg2
  have u8 : ¬ P 6 := fun opp => cl524 opp u7
  have u9 : ¬ P 16 := fun opp => cl602 opp arg2
  have u10 : ¬ P 279 := fun opp => cl250 arg0 opp
  have u11 : ¬ P 194 := fun opp => cl333 arg0 opp
  have u12 : ¬ P 15 := fun opp => cl633 opp arg0 arg1 arg2
  have u13 : P 17 := Classical.byContradiction fun opp => cl4 u12 u9 opp u5 u1
  have u14 : ¬ P 7 := fun opp => cl369 opp u13
  have u15 : P 5 := Classical.byContradiction fun opp => cl2 opp u8 u14 u6 u0
  have u16 : ¬ P 193 := fun opp => cl635 opp u13 u10 u3
  have u17 : P 277 := Classical.byContradiction fun opp => cl611 opp u16 u3 u10 u11 arg2
  have u18 : ¬ P 282 := fun opp => cl199 u17 opp
  have u19 : ¬ P 99 := fun opp => cl209 opp u17
  have u20 : P 67 := Classical.byContradiction fun opp => cl612 opp u19 arg1 arg2
  have u21 : ¬ P 271 := fun opp => cl595 opp u19 arg2
  have u22 : ¬ P 83 := fun opp => cl308 u20 opp
  have u23 : P 123 := Classical.byContradiction fun opp => cl634 u16 u20 opp arg0 arg2
  have u24 : P 191 := Classical.byContradiction fun opp => cl604 u16 opp u20 u3 u10 u11 arg2
  have u25 : ¬ P 87 := fun opp => cl226 opp u23
  have u26 : ¬ P 272 := fun opp => cl499 u23 u24 opp u17
  have u27 : ¬ P 268 := fun opp => cl484 u20 u23 opp
  have u28 : ¬ P 281 := fun opp => cl274 u24 opp
  have u29 : ¬ P 283 := fun opp => cl449 u23 u24 opp
  have u30 : P 264 := Classical.byContradiction fun opp => cl577 u15 u21 opp u4 u1 u26 u27 u22 arg2 u25
  have u31 : P 280 := Classical.byContradiction fun opp => cl21 opp u28 u18 u29 u2
  exact cl498 arg2 u23 u30 u31

private theorem rup637 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl561 : Clause561 P)
    (cl481 : Clause481 P)
    (cl484 : Clause484 P)
    (cl308 : Clause308 P)
    (cl580 : Clause580 P)
    (cl226 : Clause226 P)
    (cl585 : Clause585 P)
    (cl199 : Clause199 P)
    (cl209 : Clause209 P)
    (cl317 : Clause317 P)
    (cl445 : Clause445 P)
    (cl595 : Clause595 P)
    (cl15 : Clause15 P)
    (cl577 : Clause577 P)
    (cl274 : Clause274 P)
    (cl449 : Clause449 P)
    (cl498 : Clause498 P)
    (cl21 : Clause21 P) : Clause637 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 284 := fun opp => cl561 opp
  have u2 : ¬ P 272 := fun opp => cl481 arg2 arg4 opp
  have u3 : ¬ P 268 := fun opp => cl484 arg2 arg4 opp
  have u4 : ¬ P 83 := fun opp => cl308 arg2 opp
  have u5 : ¬ P 194 := fun opp => cl580 opp arg5 arg4
  have u6 : ¬ P 87 := fun opp => cl226 opp arg4
  have u7 : P 11 := Classical.byContradiction fun opp => cl585 opp arg5
  have u8 : ¬ P 282 := fun opp => cl199 arg0 opp
  have u9 : ¬ P 99 := fun opp => cl209 opp arg0
  have u10 : ¬ P 192 := fun opp => cl317 opp arg0
  have u11 : ¬ P 190 := fun opp => cl445 arg2 opp arg0
  have u12 : ¬ P 271 := fun opp => cl595 opp u9 arg5
  have u13 : P 191 := Classical.byContradiction fun opp => cl15 u11 opp u10 arg1 u5
  have u14 : P 264 := Classical.byContradiction fun opp => cl577 arg3 u12 opp u7 u0 u2 u3 u4 arg5 u6
  have u15 : ¬ P 281 := fun opp => cl274 u13 opp
  have u16 : ¬ P 283 := fun opp => cl449 arg4 u13 opp
  have u17 : ¬ P 280 := fun opp => cl498 arg5 arg4 u14 opp
  exact cl21 u17 u15 u8 u16 u1

private theorem rup638 (P : Nat → Prop)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl455 : Clause455 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl585 : Clause585 P)
    (cl443 : Clause443 P)
    (cl636 : Clause636 P)
    (cl344 : Clause344 P)
    (cl271 : Clause271 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl489 : Clause489 P)
    (cl17 : Clause17 P)
    (cl12 : Clause12 P)
    (cl289 : Clause289 P) : Clause638 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 234 := fun opp => cl175 opp
  have u1 : ¬ P 233 := fun opp => cl174 opp
  have u2 : ¬ P 230 := fun opp => cl173 opp
  have u3 : ¬ P 229 := fun opp => cl154 opp
  have u4 : ¬ P 226 := fun opp => cl153 opp
  have u5 : ¬ P 225 := fun opp => cl152 opp
  have u6 : ¬ P 220 := fun opp => cl164 opp
  have u7 : ¬ P 222 := fun opp => cl128 opp
  have u8 : ¬ P 221 := fun opp => cl127 opp
  have u9 : ¬ P 219 := fun opp => cl122 opp
  have u10 : ¬ P 218 := fun opp => cl121 opp
  have u11 : ¬ P 217 := fun opp => cl120 opp
  have u12 : ¬ P 216 := fun opp => cl119 opp
  have u13 : ¬ P 215 := fun opp => cl118 opp
  have u14 : ¬ P 149 := fun opp => cl124 opp
  have u15 : ¬ P 148 := fun opp => cl123 opp
  have u16 : ¬ P 141 := fun opp => cl117 opp
  have u17 : ¬ P 140 := fun opp => cl116 opp
  have u18 : ¬ P 137 := fun opp => cl115 opp
  have u19 : ¬ P 136 := fun opp => cl114 opp
  have u20 : ¬ P 135 := fun opp => cl113 opp
  have u21 : ¬ P 134 := fun opp => cl112 opp
  have u22 : ¬ P 133 := fun opp => cl111 opp
  have u23 : ¬ P 132 := fun opp => cl110 opp
  have u24 : ¬ P 131 := fun opp => cl109 opp
  have u25 : ¬ P 130 := fun opp => cl108 opp
  have u26 : ¬ P 232 := fun opp => cl455 arg4 arg2 opp
  have u27 : ¬ P 228 := fun opp => cl277 arg2 opp
  have u28 : ¬ P 143 := fun opp => cl238 arg2 opp
  have u29 : P 11 := Classical.byContradiction fun opp => cl585 opp arg4
  have u30 : ¬ P 66 := fun opp => cl443 u29 opp arg3
  have u31 : ¬ P 146 := fun opp => cl636 opp u30 arg4
  have u32 : ¬ P 138 := fun opp => cl344 opp arg3
  have u33 : ¬ P 223 := fun opp => cl271 opp arg3
  have u34 : ¬ P 145 := fun opp => cl240 u29 opp
  have u35 : ¬ P 144 := fun opp => cl239 u29 opp
  have u36 : ¬ P 227 := fun opp => cl264 opp arg0
  have u37 : ¬ P 231 := fun opp => cl265 opp arg0
  have u38 : ¬ P 142 := fun opp => cl489 arg4 opp arg0
  have u39 : P 224 := Classical.byContradiction fun opp => cl17 u13 u12 u11 u10 u9 u6 u8 u7 u33 opp u5 u4 u36 u27 u3 u2 u37 u26 u1 u0
  have u40 : P 139 := Classical.byContradiction fun opp => cl12 u25 u24 u23 u22 u21 u20 u19 u18 u32 opp u17 u16 u38 u28 u35 u34 u31 arg1 u15 u14
  exact cl289 u40 u39

private theorem rup639 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl585 : Clause585 P)
    (cl382 : Clause382 P)
    (cl602 : Clause602 P)
    (cl538 : Clause538 P)
    (cl443 : Clause443 P)
    (cl632 : Clause632 P)
    (cl613 : Clause613 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl580 : Clause580 P)
    (cl257 : Clause257 P)
    (cl638 : Clause638 P)
    (cl635 : Clause635 P)
    (cl611 : Clause611 P)
    (cl637 : Clause637 P) : Clause639 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 14 := fun opp => cl185 opp arg3
  have u3 : ¬ P 6 := fun opp => cl524 opp u2
  have u4 : P 11 := Classical.byContradiction fun opp => cl585 opp arg3
  have u5 : ¬ P 8 := fun opp => cl382 opp u4
  have u6 : ¬ P 16 := fun opp => cl602 opp arg3
  have u7 : ¬ P 18 := fun opp => cl538 opp u4
  have u8 : ¬ P 66 := fun opp => cl443 u4 opp arg2
  have u9 : ¬ P 275 := fun opp => cl632 opp arg3
  have u10 : ¬ P 15 := fun opp => cl613 u9 u8 opp arg3 arg1
  have u11 : P 17 := Classical.byContradiction fun opp => cl4 u10 u6 opp u7 u0
  have u12 : ¬ P 7 := fun opp => cl369 opp u11
  have u13 : P 5 := Classical.byContradiction fun opp => cl2 opp u3 u12 u5 u1
  have u14 : ¬ P 194 := fun opp => cl580 opp arg3 arg1
  have u15 : ¬ P 147 := fun opp => cl257 arg0 opp
  have u16 : ¬ P 279 := fun opp => cl638 opp u15 arg1 arg2 arg3
  have u17 : ¬ P 193 := fun opp => cl635 opp u11 u16 u9
  have u18 : P 277 := Classical.byContradiction fun opp => cl611 opp u17 u9 u16 u14 arg3
  exact cl637 u18 u17 arg0 u13 arg1 arg3

private theorem rup640 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl249 : Clause249 P)
    (cl251 : Clause251 P)
    (cl8 : Clause8 P) : Clause640 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 58 := fun opp => cl249 opp arg0
  have u17 : ¬ P 62 := fun opp => cl251 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u16 u15 u5 u4 u17 u14 u3 u2 arg2 arg1 u1 u0

private theorem rup641 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl585 : Clause585 P)
    (cl443 : Clause443 P)
    (cl632 : Clause632 P)
    (cl538 : Clause538 P)
    (cl602 : Clause602 P)
    (cl580 : Clause580 P)
    (cl613 : Clause613 P)
    (cl4 : Clause4 P)
    (cl639 : Clause639 P)
    (cl612 : Clause612 P)
    (cl209 : Clause209 P)
    (cl640 : Clause640 P)
    (cl635 : Clause635 P)
    (cl611 : Clause611 P) : Clause641 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u2 : ¬ P 66 := fun opp => cl443 u1 opp arg1
  have u3 : ¬ P 275 := fun opp => cl632 opp arg2
  have u4 : ¬ P 18 := fun opp => cl538 opp u1
  have u5 : ¬ P 16 := fun opp => cl602 opp arg2
  have u6 : ¬ P 194 := fun opp => cl580 opp arg2 arg0
  have u7 : ¬ P 15 := fun opp => cl613 u3 u2 opp arg2 arg0
  have u8 : P 17 := Classical.byContradiction fun opp => cl4 u7 u5 opp u4 u0
  have u9 : ¬ P 67 := fun opp => cl639 opp arg0 arg1 arg2
  have u10 : P 99 := Classical.byContradiction fun opp => cl612 u9 opp u2 arg2
  have u11 : ¬ P 277 := fun opp => cl209 u10 opp
  have u12 : ¬ P 279 := fun opp => cl640 opp u9 u2 arg2
  have u13 : ¬ P 193 := fun opp => cl635 opp u8 u12 u3
  exact cl611 u11 u13 u3 u12 u6 arg2

private theorem rup642 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl327 : Clause327 P)
    (cl414 : Clause414 P)
    (cl8 : Clause8 P) : Clause642 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 63 := fun opp => cl254 arg3 opp
  have u15 : ¬ P 59 := fun opp => cl214 arg3 opp
  have u16 : ¬ P 62 := fun opp => cl327 opp arg0
  have u17 : ¬ P 58 := fun opp => cl414 opp arg0
  exact cl8 u13 u6 u12 u7 u11 u10 u9 u8 u17 u15 u5 u4 u16 u14 u3 u2 arg2 arg1 u1 u0

private theorem rup643 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl582 : Clause582 P)
    (cl632 : Clause632 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl612 : Clause612 P)
    (cl640 : Clause640 P)
    (cl209 : Clause209 P)
    (cl642 : Clause642 P)
    (cl611 : Clause611 P)
    (cl605 : Clause605 P)
    (cl635 : Clause635 P)
    (cl2 : Clause2 P)
    (cl4 : Clause4 P)
    (cl396 : Clause396 P) : Clause643 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 19 := fun opp => cl582 opp
  have u2 : ¬ P 275 := fun opp => cl632 opp arg2
  have u3 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u4 : ¬ P 18 := fun opp => cl538 opp u3
  have u5 : ¬ P 8 := fun opp => cl382 opp u3
  have u6 : ¬ P 14 := fun opp => cl185 opp arg2
  have u7 : ¬ P 6 := fun opp => cl524 opp u6
  have u8 : ¬ P 16 := fun opp => cl602 opp arg2
  have u9 : P 99 := Classical.byContradiction fun opp => cl612 arg0 opp arg1 arg2
  have u10 : ¬ P 279 := fun opp => cl640 opp arg0 arg1 arg2
  have u11 : ¬ P 277 := fun opp => cl209 u9 opp
  have u12 : ¬ P 194 := fun opp => cl642 opp arg0 arg1 arg2
  have u13 : P 193 := Classical.byContradiction fun opp => cl611 u11 opp u2 u10 u12 arg2
  have u14 : ¬ P 7 := fun opp => cl605 u13 u2 u10 opp
  have u15 : ¬ P 17 := fun opp => cl635 u13 opp u10 u2
  have u16 : P 5 := Classical.byContradiction fun opp => cl2 opp u7 u14 u5 u0
  have u17 : P 15 := Classical.byContradiction fun opp => cl4 opp u8 u15 u4 u1
  exact cl396 u16 u17

private theorem rup644 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl582 : Clause582 P)
    (cl632 : Clause632 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl326 : Clause326 P)
    (cl605 : Clause605 P)
    (cl635 : Clause635 P)
    (cl2 : Clause2 P)
    (cl4 : Clause4 P)
    (cl396 : Clause396 P) : Clause644 P := by
  intro arg0 arg1
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 19 := fun opp => cl582 opp
  have u2 : ¬ P 275 := fun opp => cl632 opp arg1
  have u3 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u4 : ¬ P 18 := fun opp => cl538 opp u3
  have u5 : ¬ P 8 := fun opp => cl382 opp u3
  have u6 : ¬ P 14 := fun opp => cl185 opp arg1
  have u7 : ¬ P 6 := fun opp => cl524 opp u6
  have u8 : ¬ P 16 := fun opp => cl602 opp arg1
  have u9 : ¬ P 279 := fun opp => cl326 arg0 opp
  have u10 : ¬ P 7 := fun opp => cl605 arg0 u2 u9 opp
  have u11 : ¬ P 17 := fun opp => cl635 arg0 opp u9 u2
  have u12 : P 5 := Classical.byContradiction fun opp => cl2 opp u7 u10 u5 u0
  have u13 : P 15 := Classical.byContradiction fun opp => cl4 opp u8 u11 u4 u1
  exact cl396 u12 u13

private theorem rup645 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl329 : Clause329 P)
    (cl334 : Clause334 P)
    (cl415 : Clause415 P)
    (cl11 : Clause11 P) : Clause645 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 118 := fun opp => cl329 opp arg0
  have u15 : ¬ P 126 := fun opp => cl334 opp arg0
  have u16 : ¬ P 122 := fun opp => cl415 opp arg0
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u14 arg3 u5 u4 u16 arg2 u3 u2 u15 arg1 u1 u0

private theorem rup646 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl256 : Clause256 P)
    (cl641 : Clause641 P)
    (cl585 : Clause585 P)
    (cl443 : Clause443 P)
    (cl643 : Clause643 P)
    (cl258 : Clause258 P)
    (cl645 : Clause645 P)
    (cl644 : Clause644 P)
    (cl632 : Clause632 P)
    (cl611 : Clause611 P)
    (cl604 : Clause604 P)
    (cl200 : Clause200 P)
    (cl421 : Clause421 P)
    (cl356 : Clause356 P)
    (cl11 : Clause11 P) : Clause646 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 119 := fun opp => cl256 arg2 opp
  have u15 : ¬ P 123 := fun opp => cl641 opp arg1 arg2
  have u16 : P 11 := Classical.byContradiction fun opp => cl585 opp arg2
  have u17 : ¬ P 66 := fun opp => cl443 u16 opp arg1
  have u18 : P 67 := Classical.byContradiction fun opp => cl643 opp u17 arg2
  have u19 : ¬ P 127 := fun opp => cl258 u18 opp
  have u20 : ¬ P 194 := fun opp => cl645 opp u19 u15 u14
  have u21 : ¬ P 193 := fun opp => cl644 opp arg2
  have u22 : ¬ P 275 := fun opp => cl632 opp arg2
  have u23 : P 277 := Classical.byContradiction fun opp => cl611 opp u21 u22 arg0 u20 arg2
  have u24 : P 191 := Classical.byContradiction fun opp => cl604 u21 opp u18 u22 arg0 u20 arg2
  have u25 : ¬ P 122 := fun opp => cl200 opp u23
  have u26 : ¬ P 118 := fun opp => cl421 opp u23
  have u27 : ¬ P 126 := fun opp => cl356 opp u24
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u26 u14 u5 u4 u25 u15 u3 u2 u27 u19 u1 u0

private theorem rup647 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl200 : Clause200 P)
    (cl421 : Clause421 P)
    (cl11 : Clause11 P) : Clause647 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 122 := fun opp => cl200 opp arg0
  have u15 : ¬ P 118 := fun opp => cl421 opp arg0
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u15 arg4 u5 u4 u14 arg3 u3 u2 arg1 arg2 u1 u0

private theorem rup648 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl186 : Clause186 P)
    (cl255 : Clause255 P)
    (cl350 : Clause350 P)
    (cl411 : Clause411 P)
    (cl15 : Clause15 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl21 : Clause21 P) : Clause648 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 191 := fun opp => cl186 arg0 opp
  have u2 : ¬ P 283 := fun opp => cl255 arg0 opp
  have u3 : ¬ P 282 := fun opp => cl350 arg0 opp
  have u4 : ¬ P 192 := fun opp => cl411 arg0 opp
  have u5 : P 190 := Classical.byContradiction fun opp => cl15 opp u1 u4 arg2 arg1
  have u6 : ¬ P 280 := fun opp => cl198 u5 opp
  have u7 : ¬ P 281 := fun opp => cl247 u5 opp
  exact cl21 u6 u7 u3 u2 u0

private theorem rup649 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl561 : Clause561 P)
    (cl644 : Clause644 P)
    (cl585 : Clause585 P)
    (cl256 : Clause256 P)
    (cl443 : Clause443 P)
    (cl641 : Clause641 P)
    (cl643 : Clause643 P)
    (cl258 : Clause258 P)
    (cl645 : Clause645 P)
    (cl646 : Clause646 P)
    (cl417 : Clause417 P)
    (cl648 : Clause648 P)
    (cl11 : Clause11 P)
    (cl190 : Clause190 P)
    (cl270 : Clause270 P)
    (cl351 : Clause351 P)
    (cl352 : Clause352 P)
    (cl15 : Clause15 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl21 : Clause21 P) : Clause649 P := by
  intro arg0 arg1
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 284 := fun opp => cl561 opp
  have u15 : ¬ P 193 := fun opp => cl644 opp arg1
  have u16 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u17 : ¬ P 119 := fun opp => cl256 arg1 opp
  have u18 : ¬ P 66 := fun opp => cl443 u16 opp arg0
  have u19 : ¬ P 123 := fun opp => cl641 opp arg0 arg1
  have u20 : P 67 := Classical.byContradiction fun opp => cl643 opp u18 arg1
  have u21 : ¬ P 127 := fun opp => cl258 u20 opp
  have u22 : ¬ P 194 := fun opp => cl645 opp u21 u19 u17
  have u23 : P 279 := Classical.byContradiction fun opp => cl646 opp arg0 arg1
  have u24 : ¬ P 126 := fun opp => cl417 opp u23
  have u25 : ¬ P 118 := fun opp => cl648 opp u22 u15
  have u26 : P 122 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u25 u17 u5 u4 opp u19 u3 u2 u24 u21 u1 u0
  have u27 : ¬ P 192 := fun opp => cl190 u26 opp
  have u28 : ¬ P 191 := fun opp => cl270 u26 opp
  have u29 : ¬ P 282 := fun opp => cl351 u26 opp
  have u30 : ¬ P 283 := fun opp => cl352 u26 opp
  have u31 : P 190 := Classical.byContradiction fun opp => cl15 opp u28 u27 u15 u22
  have u32 : ¬ P 280 := fun opp => cl198 u31 opp
  have u33 : ¬ P 281 := fun opp => cl247 u31 opp
  exact cl21 u32 u33 u29 u30 u14

private theorem rup650 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl561 : Clause561 P)
    (cl644 : Clause644 P)
    (cl256 : Clause256 P)
    (cl645 : Clause645 P)
    (cl648 : Clause648 P)
    (cl11 : Clause11 P)
    (cl190 : Clause190 P)
    (cl270 : Clause270 P)
    (cl351 : Clause351 P)
    (cl352 : Clause352 P)
    (cl15 : Clause15 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl21 : Clause21 P) : Clause650 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 284 := fun opp => cl561 opp
  have u15 : ¬ P 193 := fun opp => cl644 opp arg3
  have u16 : ¬ P 119 := fun opp => cl256 arg3 opp
  have u17 : ¬ P 194 := fun opp => cl645 opp arg0 arg2 u16
  have u18 : ¬ P 118 := fun opp => cl648 opp u17 u15
  have u19 : P 122 := Classical.byContradiction fun opp => cl11 u13 u12 u11 u10 u9 u8 u7 u6 u18 u16 u5 u4 opp arg2 u3 u2 arg1 arg0 u1 u0
  have u20 : ¬ P 192 := fun opp => cl190 u19 opp
  have u21 : ¬ P 191 := fun opp => cl270 u19 opp
  have u22 : ¬ P 282 := fun opp => cl351 u19 opp
  have u23 : ¬ P 283 := fun opp => cl352 u19 opp
  have u24 : P 190 := Classical.byContradiction fun opp => cl15 opp u21 u20 u15 u17
  have u25 : ¬ P 280 := fun opp => cl198 u24 opp
  have u26 : ¬ P 281 := fun opp => cl247 u24 opp
  exact cl21 u25 u26 u22 u23 u14

private theorem rup651 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl172 : Clause172 P)
    (cl171 : Clause171 P)
    (cl168 : Clause168 P)
    (cl167 : Clause167 P)
    (cl83 : Clause83 P)
    (cl82 : Clause82 P)
    (cl81 : Clause81 P)
    (cl80 : Clause80 P)
    (cl79 : Clause79 P)
    (cl78 : Clause78 P)
    (cl77 : Clause77 P)
    (cl76 : Clause76 P)
    (cl644 : Clause644 P)
    (cl632 : Clause632 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl233 : Clause233 P)
    (cl234 : Clause234 P)
    (cl258 : Clause258 P)
    (cl643 : Clause643 P)
    (cl252 : Clause252 P)
    (cl328 : Clause328 P)
    (cl611 : Clause611 P)
    (cl199 : Clause199 P)
    (cl201 : Clause201 P)
    (cl202 : Clause202 P)
    (cl317 : Clause317 P)
    (cl341 : Clause341 P)
    (cl459 : Clause459 P)
    (cl15 : Clause15 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl21 : Clause21 P)
    (cl442 : Clause442 P)
    (cl551 : Clause551 P)
    (cl522 : Clause522 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl16 : Clause16 P) : Clause651 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 4 := fun opp => cl583 opp
  have u2 : ¬ P 9 := fun opp => cl584 opp
  have u3 : ¬ P 214 := fun opp => cl172 opp
  have u4 : ¬ P 213 := fun opp => cl171 opp
  have u5 : ¬ P 206 := fun opp => cl168 opp
  have u6 : ¬ P 205 := fun opp => cl167 opp
  have u7 : ¬ P 202 := fun opp => cl83 opp
  have u8 : ¬ P 201 := fun opp => cl82 opp
  have u9 : ¬ P 200 := fun opp => cl81 opp
  have u10 : ¬ P 199 := fun opp => cl80 opp
  have u11 : ¬ P 198 := fun opp => cl79 opp
  have u12 : ¬ P 197 := fun opp => cl78 opp
  have u13 : ¬ P 196 := fun opp => cl77 opp
  have u14 : ¬ P 195 := fun opp => cl76 opp
  have u15 : ¬ P 193 := fun opp => cl644 opp arg1
  have u16 : ¬ P 275 := fun opp => cl632 opp arg1
  have u17 : ¬ P 14 := fun opp => cl185 opp arg1
  have u18 : ¬ P 6 := fun opp => cl524 opp u17
  have u19 : ¬ P 208 := fun opp => cl233 arg0 opp
  have u20 : ¬ P 212 := fun opp => cl234 arg0 opp
  have u21 : ¬ P 67 := fun opp => cl258 opp arg0
  have u22 : P 66 := Classical.byContradiction fun opp => cl643 u21 opp arg1
  have u23 : ¬ P 279 := fun opp => cl252 u22 opp
  have u24 : ¬ P 194 := fun opp => cl328 u22 opp
  have u25 : P 277 := Classical.byContradiction fun opp => cl611 opp u15 u16 u23 u24 arg1
  have u26 : ¬ P 282 := fun opp => cl199 u25 opp
  have u27 : ¬ P 203 := fun opp => cl201 opp u25
  have u28 : ¬ P 207 := fun opp => cl202 opp u25
  have u29 : ¬ P 192 := fun opp => cl317 opp u25
  have u30 : ¬ P 211 := fun opp => cl341 opp u25
  have u31 : ¬ P 191 := fun opp => cl459 arg0 opp u25
  have u32 : P 190 := Classical.byContradiction fun opp => cl15 opp u31 u29 u15 u24
  have u33 : ¬ P 280 := fun opp => cl198 u32 opp
  have u34 : ¬ P 281 := fun opp => cl247 u32 opp
  have u35 : P 283 := Classical.byContradiction fun opp => cl21 u33 u34 u26 opp u0
  have u36 : ¬ P 204 := fun opp => cl442 opp u25 u35
  have u37 : ¬ P 5 := fun opp => cl551 opp u20 u19 u36 u27 u28 u30
  have u38 : P 0 := Classical.byContradiction fun opp => cl522 u18 opp u1 u37 u2
  have u39 : ¬ P 209 := fun opp => cl204 u38 opp
  have u40 : ¬ P 210 := fun opp => cl205 u38 opp
  exact cl16 u14 u13 u12 u11 u10 u9 u8 u7 u27 u36 u6 u5 u28 u19 u39 u40 u30 u20 u4 u3

private theorem rup652 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl651 : Clause651 P)
    (cl644 : Clause644 P)
    (cl632 : Clause632 P)
    (cl256 : Clause256 P)
    (cl645 : Clause645 P)
    (cl650 : Clause650 P)
    (cl232 : Clause232 P)
    (cl356 : Clause356 P)
    (cl357 : Clause357 P)
    (cl417 : Clause417 P)
    (cl15 : Clause15 P)
    (cl611 : Clause611 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl199 : Clause199 P)
    (cl21 : Clause21 P) : Clause652 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 127 := fun opp => cl651 opp arg1
  have u2 : ¬ P 193 := fun opp => cl644 opp arg1
  have u3 : ¬ P 275 := fun opp => cl632 opp arg1
  have u4 : ¬ P 119 := fun opp => cl256 arg1 opp
  have u5 : ¬ P 194 := fun opp => cl645 opp u1 arg0 u4
  have u6 : P 126 := Classical.byContradiction fun opp => cl650 u1 opp arg0 arg1
  have u7 : ¬ P 283 := fun opp => cl232 u6 opp
  have u8 : ¬ P 191 := fun opp => cl356 u6 opp
  have u9 : ¬ P 192 := fun opp => cl357 u6 opp
  have u10 : ¬ P 279 := fun opp => cl417 u6 opp
  have u11 : P 190 := Classical.byContradiction fun opp => cl15 opp u8 u9 u2 u5
  have u12 : P 277 := Classical.byContradiction fun opp => cl611 opp u2 u3 u10 u5 arg1
  have u13 : ¬ P 280 := fun opp => cl198 u11 opp
  have u14 : ¬ P 281 := fun opp => cl247 u11 opp
  have u15 : ¬ P 282 := fun opp => cl199 u12 opp
  exact cl21 u13 u14 u15 u7 u0

private theorem rup653 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl652 : Clause652 P)
    (cl580 : Clause580 P)
    (cl644 : Clause644 P)
    (cl632 : Clause632 P)
    (cl232 : Clause232 P)
    (cl356 : Clause356 P)
    (cl357 : Clause357 P)
    (cl417 : Clause417 P)
    (cl15 : Clause15 P)
    (cl611 : Clause611 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl199 : Clause199 P)
    (cl21 : Clause21 P) : Clause653 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : P 123 := Classical.byContradiction fun opp => cl652 opp arg1
  have u2 : ¬ P 194 := fun opp => cl580 opp arg1 u1
  have u3 : ¬ P 193 := fun opp => cl644 opp arg1
  have u4 : ¬ P 275 := fun opp => cl632 opp arg1
  have u5 : ¬ P 283 := fun opp => cl232 arg0 opp
  have u6 : ¬ P 191 := fun opp => cl356 arg0 opp
  have u7 : ¬ P 192 := fun opp => cl357 arg0 opp
  have u8 : ¬ P 279 := fun opp => cl417 arg0 opp
  have u9 : P 190 := Classical.byContradiction fun opp => cl15 opp u6 u7 u3 u2
  have u10 : P 277 := Classical.byContradiction fun opp => cl611 opp u3 u4 u8 u2 arg1
  have u11 : ¬ P 280 := fun opp => cl198 u9 opp
  have u12 : ¬ P 281 := fun opp => cl247 u9 opp
  have u13 : ¬ P 282 := fun opp => cl199 u10 opp
  exact cl21 u11 u12 u13 u5 u0

private theorem rup654 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl124 : Clause124 P)
    (cl123 : Clause123 P)
    (cl117 : Clause117 P)
    (cl116 : Clause116 P)
    (cl115 : Clause115 P)
    (cl114 : Clause114 P)
    (cl113 : Clause113 P)
    (cl112 : Clause112 P)
    (cl111 : Clause111 P)
    (cl110 : Clause110 P)
    (cl109 : Clause109 P)
    (cl108 : Clause108 P)
    (cl652 : Clause652 P)
    (cl455 : Clause455 P)
    (cl277 : Clause277 P)
    (cl238 : Clause238 P)
    (cl585 : Clause585 P)
    (cl240 : Clause240 P)
    (cl239 : Clause239 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl254 : Clause254 P)
    (cl214 : Clause214 P)
    (cl249 : Clause249 P)
    (cl250 : Clause250 P)
    (cl251 : Clause251 P)
    (cl252 : Clause252 P)
    (cl263 : Clause263 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl489 : Clause489 P)
    (cl590 : Clause590 P)
    (cl8 : Clause8 P)
    (cl17 : Clause17 P)
    (cl522 : Clause522 P)
    (cl257 : Clause257 P)
    (cl289 : Clause289 P)
    (cl488 : Clause488 P)
    (cl12 : Clause12 P) : Clause654 P := by
  intro arg0 arg1
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 65 := fun opp => cl90 opp
  have u3 : ¬ P 64 := fun opp => cl89 opp
  have u4 : ¬ P 61 := fun opp => cl166 opp
  have u5 : ¬ P 60 := fun opp => cl165 opp
  have u6 : ¬ P 51 := fun opp => cl163 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 57 := fun opp => cl88 opp
  have u9 : ¬ P 56 := fun opp => cl87 opp
  have u10 : ¬ P 55 := fun opp => cl86 opp
  have u11 : ¬ P 54 := fun opp => cl85 opp
  have u12 : ¬ P 52 := fun opp => cl125 opp
  have u13 : ¬ P 50 := fun opp => cl84 opp
  have u14 : ¬ P 234 := fun opp => cl175 opp
  have u15 : ¬ P 233 := fun opp => cl174 opp
  have u16 : ¬ P 230 := fun opp => cl173 opp
  have u17 : ¬ P 229 := fun opp => cl154 opp
  have u18 : ¬ P 226 := fun opp => cl153 opp
  have u19 : ¬ P 225 := fun opp => cl152 opp
  have u20 : ¬ P 220 := fun opp => cl164 opp
  have u21 : ¬ P 222 := fun opp => cl128 opp
  have u22 : ¬ P 221 := fun opp => cl127 opp
  have u23 : ¬ P 219 := fun opp => cl122 opp
  have u24 : ¬ P 218 := fun opp => cl121 opp
  have u25 : ¬ P 217 := fun opp => cl120 opp
  have u26 : ¬ P 216 := fun opp => cl119 opp
  have u27 : ¬ P 215 := fun opp => cl118 opp
  have u28 : ¬ P 4 := fun opp => cl583 opp
  have u29 : ¬ P 9 := fun opp => cl584 opp
  have u30 : ¬ P 149 := fun opp => cl124 opp
  have u31 : ¬ P 148 := fun opp => cl123 opp
  have u32 : ¬ P 141 := fun opp => cl117 opp
  have u33 : ¬ P 140 := fun opp => cl116 opp
  have u34 : ¬ P 137 := fun opp => cl115 opp
  have u35 : ¬ P 136 := fun opp => cl114 opp
  have u36 : ¬ P 135 := fun opp => cl113 opp
  have u37 : ¬ P 134 := fun opp => cl112 opp
  have u38 : ¬ P 133 := fun opp => cl111 opp
  have u39 : ¬ P 132 := fun opp => cl110 opp
  have u40 : ¬ P 131 := fun opp => cl109 opp
  have u41 : ¬ P 130 := fun opp => cl108 opp
  have u42 : P 123 := Classical.byContradiction fun opp => cl652 opp arg1
  have u43 : ¬ P 232 := fun opp => cl455 arg1 u42 opp
  have u44 : ¬ P 228 := fun opp => cl277 u42 opp
  have u45 : ¬ P 143 := fun opp => cl238 u42 opp
  have u46 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u47 : ¬ P 145 := fun opp => cl240 u46 opp
  have u48 : ¬ P 144 := fun opp => cl239 u46 opp
  have u49 : ¬ P 14 := fun opp => cl185 opp arg1
  have u50 : ¬ P 6 := fun opp => cl524 opp u49
  have u51 : ¬ P 63 := fun opp => cl254 arg1 opp
  have u52 : ¬ P 59 := fun opp => cl214 arg1 opp
  have u53 : ¬ P 58 := fun opp => cl249 opp arg0
  have u54 : ¬ P 146 := fun opp => cl250 opp arg0
  have u55 : ¬ P 62 := fun opp => cl251 opp arg0
  have u56 : ¬ P 66 := fun opp => cl252 opp arg0
  have u57 : ¬ P 223 := fun opp => cl263 opp arg0
  have u58 : ¬ P 227 := fun opp => cl264 opp arg0
  have u59 : ¬ P 231 := fun opp => cl265 opp arg0
  have u60 : ¬ P 142 := fun opp => cl489 arg1 opp arg0
  have u61 : ¬ P 0 := fun opp => cl590 arg0 opp arg1 u42
  have u62 : P 67 := Classical.byContradiction fun opp => cl8 u13 u6 u12 u7 u11 u10 u9 u8 u53 u52 u5 u4 u55 u51 u3 u2 u56 opp u1 u0
  have u63 : P 224 := Classical.byContradiction fun opp => cl17 u27 u26 u25 u24 u23 u20 u22 u21 u57 opp u19 u18 u58 u44 u17 u16 u59 u43 u15 u14
  have u64 : P 5 := Classical.byContradiction fun opp => cl522 u50 u61 u28 opp u29
  have u65 : ¬ P 147 := fun opp => cl257 u62 opp
  have u66 : ¬ P 139 := fun opp => cl289 opp u63
  have u67 : ¬ P 138 := fun opp => cl488 u64 opp arg0
  exact cl12 u41 u40 u39 u38 u37 u36 u35 u34 u67 u66 u33 u32 u60 u45 u48 u47 u54 u65 u31 u30

private theorem rup655 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl162 : Clause162 P)
    (cl161 : Clause161 P)
    (cl160 : Clause160 P)
    (cl159 : Clause159 P)
    (cl169 : Clause169 P)
    (cl130 : Clause130 P)
    (cl129 : Clause129 P)
    (cl95 : Clause95 P)
    (cl94 : Clause94 P)
    (cl93 : Clause93 P)
    (cl92 : Clause92 P)
    (cl91 : Clause91 P)
    (cl644 : Clause644 P)
    (cl652 : Clause652 P)
    (cl580 : Clause580 P)
    (cl632 : Clause632 P)
    (cl654 : Clause654 P)
    (cl611 : Clause611 P)
    (cl317 : Clause317 P)
    (cl354 : Clause354 P)
    (cl219 : Clause219 P)
    (cl649 : Clause649 P)
    (cl585 : Clause585 P)
    (cl538 : Clause538 P)
    (cl382 : Clause382 P)
    (cl185 : Clause185 P)
    (cl524 : Clause524 P)
    (cl602 : Clause602 P)
    (cl604 : Clause604 P)
    (cl643 : Clause643 P)
    (cl15 : Clause15 P)
    (cl218 : Clause218 P)
    (cl444 : Clause444 P)
    (cl501 : Clause501 P)
    (cl616 : Clause616 P)
    (cl4 : Clause4 P)
    (cl369 : Clause369 P)
    (cl2 : Clause2 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl18 : Clause18 P) : Clause655 P := by
  intro arg0 arg1
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 250 := fun opp => cl162 opp
  have u3 : ¬ P 249 := fun opp => cl161 opp
  have u4 : ¬ P 246 := fun opp => cl160 opp
  have u5 : ¬ P 245 := fun opp => cl159 opp
  have u6 : ¬ P 239 := fun opp => cl169 opp
  have u7 : ¬ P 242 := fun opp => cl130 opp
  have u8 : ¬ P 241 := fun opp => cl129 opp
  have u9 : ¬ P 240 := fun opp => cl95 opp
  have u10 : ¬ P 238 := fun opp => cl94 opp
  have u11 : ¬ P 237 := fun opp => cl93 opp
  have u12 : ¬ P 236 := fun opp => cl92 opp
  have u13 : ¬ P 235 := fun opp => cl91 opp
  have u14 : ¬ P 193 := fun opp => cl644 opp arg1
  have u15 : P 123 := Classical.byContradiction fun opp => cl652 opp arg1
  have u16 : ¬ P 194 := fun opp => cl580 opp arg1 u15
  have u17 : ¬ P 275 := fun opp => cl632 opp arg1
  have u18 : ¬ P 279 := fun opp => cl654 opp arg1
  have u19 : P 277 := Classical.byContradiction fun opp => cl611 opp u14 u17 u18 u16 arg1
  have u20 : ¬ P 192 := fun opp => cl317 opp u19
  have u21 : ¬ P 248 := fun opp => cl354 u15 opp
  have u22 : ¬ P 252 := fun opp => cl219 u15 opp
  have u23 : ¬ P 243 := fun opp => cl649 opp arg1
  have u24 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u25 : ¬ P 18 := fun opp => cl538 opp u24
  have u26 : ¬ P 8 := fun opp => cl382 opp u24
  have u27 : ¬ P 14 := fun opp => cl185 opp arg1
  have u28 : ¬ P 6 := fun opp => cl524 opp u27
  have u29 : ¬ P 16 := fun opp => cl602 opp arg1
  have u30 : ¬ P 67 := fun opp => cl604 u14 arg0 opp u17 u18 u16 arg1
  have u31 : P 66 := Classical.byContradiction fun opp => cl643 u30 opp arg1
  have u32 : P 190 := Classical.byContradiction fun opp => cl15 opp arg0 u20 u14 u16
  have u33 : ¬ P 251 := fun opp => cl218 u31 opp
  have u34 : ¬ P 247 := fun opp => cl444 u24 u31 opp
  have u35 : ¬ P 244 := fun opp => cl501 arg1 u15 u32 opp
  have u36 : ¬ P 15 := fun opp => cl616 opp u34 u23 u33 u35 u21 u22
  have u37 : P 17 := Classical.byContradiction fun opp => cl4 u36 u29 opp u25 u0
  have u38 : ¬ P 7 := fun opp => cl369 opp u37
  have u39 : P 5 := Classical.byContradiction fun opp => cl2 opp u28 u38 u26 u1
  have u40 : ¬ P 253 := fun opp => cl401 u39 opp
  have u41 : ¬ P 254 := fun opp => cl402 u39 opp
  exact cl18 u13 u12 u11 u10 u6 u9 u8 u7 u23 u35 u5 u4 u34 u21 u3 u2 u33 u22 u40 u41

private theorem rup656 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl652 : Clause652 P)
    (cl655 : Clause655 P)
    (cl274 : Clause274 P)
    (cl644 : Clause644 P)
    (cl580 : Clause580 P)
    (cl632 : Clause632 P)
    (cl654 : Clause654 P)
    (cl611 : Clause611 P)
    (cl199 : Clause199 P)
    (cl449 : Clause449 P)
    (cl21 : Clause21 P)
    (cl498 : Clause498 P)
    (cl456 : Clause456 P)
    (cl499 : Clause499 P)
    (cl209 : Clause209 P)
    (cl595 : Clause595 P)
    (cl585 : Clause585 P)
    (cl465 : Clause465 P)
    (cl466 : Clause466 P)
    (cl19 : Clause19 P) : Clause656 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 274 := fun opp => cl177 opp
  have u2 : ¬ P 273 := fun opp => cl176 opp
  have u3 : ¬ P 270 := fun opp => cl158 opp
  have u4 : ¬ P 269 := fun opp => cl157 opp
  have u5 : ¬ P 266 := fun opp => cl156 opp
  have u6 : ¬ P 265 := fun opp => cl155 opp
  have u7 : ¬ P 262 := fun opp => cl138 opp
  have u8 : ¬ P 261 := fun opp => cl137 opp
  have u9 : ¬ P 260 := fun opp => cl136 opp
  have u10 : ¬ P 259 := fun opp => cl135 opp
  have u11 : ¬ P 258 := fun opp => cl134 opp
  have u12 : ¬ P 257 := fun opp => cl133 opp
  have u13 : ¬ P 256 := fun opp => cl132 opp
  have u14 : ¬ P 255 := fun opp => cl131 opp
  have u15 : P 123 := Classical.byContradiction fun opp => cl652 opp arg1
  have u16 : P 191 := Classical.byContradiction fun opp => cl655 opp arg1
  have u17 : ¬ P 281 := fun opp => cl274 u16 opp
  have u18 : ¬ P 193 := fun opp => cl644 opp arg1
  have u19 : ¬ P 194 := fun opp => cl580 opp arg1 u15
  have u20 : ¬ P 275 := fun opp => cl632 opp arg1
  have u21 : ¬ P 279 := fun opp => cl654 opp arg1
  have u22 : P 277 := Classical.byContradiction fun opp => cl611 opp u18 u20 u21 u19 arg1
  have u23 : ¬ P 282 := fun opp => cl199 u22 opp
  have u24 : ¬ P 283 := fun opp => cl449 u15 u16 opp
  have u25 : P 280 := Classical.byContradiction fun opp => cl21 opp u17 u23 u24 u0
  have u26 : ¬ P 264 := fun opp => cl498 arg1 u15 opp u25
  have u27 : ¬ P 268 := fun opp => cl456 u15 opp u25
  have u28 : ¬ P 272 := fun opp => cl499 u15 u16 opp u22
  have u29 : ¬ P 99 := fun opp => cl209 opp u22
  have u30 : ¬ P 271 := fun opp => cl595 opp u29 arg1
  have u31 : P 11 := Classical.byContradiction fun opp => cl585 opp arg1
  have u32 : ¬ P 263 := fun opp => cl465 u31 arg0 opp
  have u33 : ¬ P 267 := fun opp => cl466 u31 arg0 opp
  exact cl19 u14 u13 u12 u11 u10 u9 u8 u7 u32 u26 u6 u5 u33 u27 u4 u3 u30 u28 u2 u1

private theorem rup657 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl584 : Clause584 P)
    (cl185 : Clause185 P)
    (cl585 : Clause585 P)
    (cl602 : Clause602 P)
    (cl524 : Clause524 P)
    (cl382 : Clause382 P)
    (cl538 : Clause538 P)
    (cl632 : Clause632 P)
    (cl644 : Clause644 P)
    (cl652 : Clause652 P)
    (cl580 : Clause580 P)
    (cl654 : Clause654 P)
    (cl611 : Clause611 P)
    (cl656 : Clause656 P)
    (cl643 : Clause643 P)
    (cl613 : Clause613 P)
    (cl637 : Clause637 P)
    (cl4 : Clause4 P)
    (cl2 : Clause2 P)
    (cl369 : Clause369 P) : Clause657 P := by
  intro arg0
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 14 := fun opp => cl185 opp arg0
  have u3 : P 11 := Classical.byContradiction fun opp => cl585 opp arg0
  have u4 : ¬ P 16 := fun opp => cl602 opp arg0
  have u5 : ¬ P 6 := fun opp => cl524 opp u2
  have u6 : ¬ P 8 := fun opp => cl382 opp u3
  have u7 : ¬ P 18 := fun opp => cl538 opp u3
  have u8 : ¬ P 275 := fun opp => cl632 opp arg0
  have u9 : ¬ P 193 := fun opp => cl644 opp arg0
  have u10 : P 123 := Classical.byContradiction fun opp => cl652 opp arg0
  have u11 : ¬ P 194 := fun opp => cl580 opp arg0 u10
  have u12 : ¬ P 279 := fun opp => cl654 opp arg0
  have u13 : P 277 := Classical.byContradiction fun opp => cl611 opp u9 u8 u12 u11 arg0
  have u14 : ¬ P 66 := fun opp => cl656 opp arg0
  have u15 : P 67 := Classical.byContradiction fun opp => cl643 opp u14 arg0
  have u16 : ¬ P 15 := fun opp => cl613 u8 u14 opp arg0 u10
  have u17 : ¬ P 5 := fun opp => cl637 u13 u9 u15 opp u10 arg0
  have u18 : P 17 := Classical.byContradiction fun opp => cl4 u16 u4 opp u7 u0
  have u19 : P 7 := Classical.byContradiction fun opp => cl2 u17 u5 opp u6 u1
  exact cl369 u19 u18

private theorem rup658 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl189 : Clause189 P)
    (cl269 : Clause269 P)
    (cl410 : Clause410 P)
    (cl7 : Clause7 P) : Clause658 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 46 := fun opp => cl189 opp arg0
  have u16 : ¬ P 38 := fun opp => cl269 opp arg0
  have u17 : ¬ P 42 := fun opp => cl410 opp arg0
  exact cl7 u14 u13 u12 u11 u10 u9 u8 u7 u16 u4 u6 u5 u17 arg1 u3 u2 u15 arg2 u1 u0

private theorem rup659 (P : Nat → Prop)
    (cl593 : Clause593 P)
    (cl207 : Clause207 P)
    (cl300 : Clause300 P)
    (cl20 : Clause20 P)
    (cl15 : Clause15 P)
    (cl588 : Clause588 P) : Clause659 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 276 := fun opp => cl593 opp arg5 arg1 arg4
  have u1 : ¬ P 277 := fun opp => cl207 arg0 opp
  have u2 : ¬ P 192 := fun opp => cl300 arg0 opp
  have u3 : P 278 := Classical.byContradiction fun opp => cl20 arg2 u0 u1 opp arg3
  have u4 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u2 arg5 arg4
  exact cl588 u3 u4

private theorem rup660 (P : Nat → Prop)
    (cl593 : Clause593 P)
    (cl187 : Clause187 P)
    (cl222 : Clause222 P)
    (cl15 : Clause15 P)
    (cl20 : Clause20 P)
    (cl588 : Clause588 P) : Clause660 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 276 := fun opp => cl593 opp arg5 arg1 arg4
  have u1 : ¬ P 192 := fun opp => cl187 arg0 opp
  have u2 : ¬ P 277 := fun opp => cl222 arg0 opp
  have u3 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u1 arg5 arg4
  have u4 : P 278 := Classical.byContradiction fun opp => cl20 arg2 u0 u2 opp arg3
  exact cl588 u4 u3

private theorem rup661 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl658 : Clause658 P)
    (cl593 : Clause593 P)
    (cl659 : Clause659 P)
    (cl660 : Clause660 P)
    (cl7 : Clause7 P)
    (cl224 : Clause224 P)
    (cl420 : Clause420 P)
    (cl542 : Clause542 P)
    (cl20 : Clause20 P)
    (cl588 : Clause588 P) : Clause661 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 191 := fun opp => cl658 opp arg0 arg5
  have u16 : ¬ P 276 := fun opp => cl593 opp arg4 u15 arg3
  have u17 : ¬ P 38 := fun opp => cl659 opp u15 arg1 arg2 arg3 arg4
  have u18 : ¬ P 42 := fun opp => cl660 opp u15 arg1 arg2 arg3 arg4
  have u19 : P 46 := Classical.byContradiction fun opp => cl7 u14 u13 u12 u11 u10 u9 u8 u7 u17 u4 u6 u5 u18 arg0 u3 u2 opp arg5 u1 u0
  have u20 : ¬ P 277 := fun opp => cl224 u19 opp
  have u21 : ¬ P 192 := fun opp => cl420 u19 opp
  have u22 : P 190 := Classical.byContradiction fun opp => cl542 u19 opp u21 arg4
  have u23 : P 278 := Classical.byContradiction fun opp => cl20 arg1 u16 u20 opp arg2
  exact cl588 u23 u22

private theorem rup662 (P : Nat → Prop)
    (cl224 : Clause224 P)
    (cl420 : Clause420 P)
    (cl542 : Clause542 P)
    (cl20 : Clause20 P)
    (cl588 : Clause588 P) : Clause662 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 277 := fun opp => cl224 arg0 opp
  have u1 : ¬ P 192 := fun opp => cl420 arg0 opp
  have u2 : P 190 := Classical.byContradiction fun opp => cl542 arg0 opp u1 arg4
  have u3 : P 278 := Classical.byContradiction fun opp => cl20 arg2 arg1 u0 opp arg3
  exact cl588 u3 u2

private theorem rup663 (P : Nat → Prop)
    (cl588 : Clause588 P)
    (cl445 : Clause445 P)
    (cl20 : Clause20 P) : Clause663 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 278 := fun opp => cl588 opp arg0
  have u1 : ¬ P 277 := fun opp => cl445 arg4 arg0 opp
  exact cl20 arg2 arg1 u1 u0 arg3

private theorem rup664 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl408 : Clause408 P)
    (cl223 : Clause223 P)
    (cl190 : Clause190 P)
    (cl357 : Clause357 P)
    (cl11 : Clause11 P) : Clause664 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 119 := fun opp => cl408 arg1 opp
  have u15 : ¬ P 123 := fun opp => cl223 arg1 opp
  have u16 : ¬ P 122 := fun opp => cl190 opp arg0
  have u17 : ¬ P 126 := fun opp => cl357 opp arg0
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 arg2 u14 u5 u4 u16 u15 u3 u2 u17 arg3 u1 u0

private theorem rup665 (P : Nat → Prop)
    (cl258 : Clause258 P)
    (cl648 : Clause648 P)
    (cl231 : Clause231 P)
    (cl661 : Clause661 P)
    (cl664 : Clause664 P)
    (cl593 : Clause593 P)
    (cl15 : Clause15 P)
    (cl663 : Clause663 P) : Clause665 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 127 := fun opp => cl258 arg5 opp
  have u1 : ¬ P 118 := fun opp => cl648 opp arg3 arg4
  have u2 : ¬ P 47 := fun opp => cl231 opp arg5
  have u3 : P 43 := Classical.byContradiction fun opp => cl661 opp arg1 arg2 arg3 arg4 u2
  have u4 : ¬ P 192 := fun opp => cl664 opp u3 u1 u0
  have u5 : ¬ P 276 := fun opp => cl593 opp arg4 arg0 arg3
  have u6 : P 190 := Classical.byContradiction fun opp => cl15 opp arg0 u4 arg4 arg3
  exact cl663 u6 u5 arg1 arg2 arg5

private theorem rup666 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl648 : Clause648 P)
    (cl258 : Clause258 P)
    (cl231 : Clause231 P)
    (cl661 : Clause661 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl665 : Clause665 P)
    (cl270 : Clause270 P)
    (cl356 : Clause356 P)
    (cl11 : Clause11 P) : Clause666 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 118 := fun opp => cl648 opp arg2 arg3
  have u15 : ¬ P 127 := fun opp => cl258 arg4 opp
  have u16 : ¬ P 47 := fun opp => cl231 opp arg4
  have u17 : P 43 := Classical.byContradiction fun opp => cl661 opp arg0 arg1 arg2 arg3 u16
  have u18 : ¬ P 123 := fun opp => cl223 u17 opp
  have u19 : ¬ P 119 := fun opp => cl408 u17 opp
  have u20 : P 191 := Classical.byContradiction fun opp => cl665 opp arg0 arg1 arg2 arg3 arg4
  have u21 : ¬ P 122 := fun opp => cl270 opp u20
  have u22 : ¬ P 126 := fun opp => cl356 opp u20
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 u14 u19 u5 u4 u21 u18 u3 u2 u22 u15 u1 u0

private theorem rup667 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl258 : Clause258 P)
    (cl231 : Clause231 P)
    (cl270 : Clause270 P)
    (cl356 : Clause356 P)
    (cl658 : Clause658 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl11 : Clause11 P) : Clause667 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 121 := fun opp => cl39 opp
  have u5 : ¬ P 120 := fun opp => cl38 opp
  have u6 : ¬ P 117 := fun opp => cl37 opp
  have u7 : ¬ P 116 := fun opp => cl36 opp
  have u8 : ¬ P 115 := fun opp => cl35 opp
  have u9 : ¬ P 114 := fun opp => cl34 opp
  have u10 : ¬ P 113 := fun opp => cl33 opp
  have u11 : ¬ P 112 := fun opp => cl32 opp
  have u12 : ¬ P 111 := fun opp => cl31 opp
  have u13 : ¬ P 110 := fun opp => cl30 opp
  have u14 : ¬ P 127 := fun opp => cl258 arg2 opp
  have u15 : ¬ P 47 := fun opp => cl231 opp arg2
  have u16 : ¬ P 122 := fun opp => cl270 opp arg0
  have u17 : ¬ P 126 := fun opp => cl356 opp arg0
  have u18 : P 43 := Classical.byContradiction fun opp => cl658 arg0 opp u15
  have u19 : ¬ P 123 := fun opp => cl223 u18 opp
  have u20 : ¬ P 119 := fun opp => cl408 u18 opp
  exact cl11 u13 u12 u11 u10 u9 u8 u7 u6 arg1 u20 u5 u4 u16 u19 u3 u2 u17 u14 u1 u0

private theorem rup668 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl258 : Clause258 P)
    (cl231 : Clause231 P)
    (cl187 : Clause187 P)
    (cl300 : Clause300 P)
    (cl420 : Clause420 P)
    (cl664 : Clause664 P)
    (cl7 : Clause7 P) : Clause668 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 127 := fun opp => cl258 arg2 opp
  have u16 : ¬ P 47 := fun opp => cl231 opp arg2
  have u17 : ¬ P 42 := fun opp => cl187 opp arg0
  have u18 : ¬ P 38 := fun opp => cl300 opp arg0
  have u19 : ¬ P 46 := fun opp => cl420 opp arg0
  have u20 : ¬ P 43 := fun opp => cl664 arg0 opp arg1 u15
  exact cl7 u14 u13 u12 u11 u10 u9 u8 u7 u18 u4 u6 u5 u17 u20 u3 u2 u19 u16 u1 u0

private theorem rup669 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl561 : Clause561 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl258 : Clause258 P)
    (cl231 : Clause231 P)
    (cl648 : Clause648 P)
    (cl667 : Clause667 P)
    (cl668 : Clause668 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl666 : Clause666 P)
    (cl253 : Clause253 P)
    (cl259 : Clause259 P)
    (cl261 : Clause261 P)
    (cl417 : Clause417 P)
    (cl7 : Clause7 P)
    (cl515 : Clause515 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl21 : Clause21 P)
    (cl11 : Clause11 P)
    (cl351 : Clause351 P) : Clause669 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 284 := fun opp => cl561 opp
  have u16 : ¬ P 129 := fun opp => cl41 opp
  have u17 : ¬ P 128 := fun opp => cl40 opp
  have u18 : ¬ P 125 := fun opp => cl107 opp
  have u19 : ¬ P 124 := fun opp => cl106 opp
  have u20 : ¬ P 121 := fun opp => cl39 opp
  have u21 : ¬ P 120 := fun opp => cl38 opp
  have u22 : ¬ P 117 := fun opp => cl37 opp
  have u23 : ¬ P 116 := fun opp => cl36 opp
  have u24 : ¬ P 115 := fun opp => cl35 opp
  have u25 : ¬ P 114 := fun opp => cl34 opp
  have u26 : ¬ P 113 := fun opp => cl33 opp
  have u27 : ¬ P 112 := fun opp => cl32 opp
  have u28 : ¬ P 111 := fun opp => cl31 opp
  have u29 : ¬ P 110 := fun opp => cl30 opp
  have u30 : ¬ P 127 := fun opp => cl258 arg2 opp
  have u31 : ¬ P 47 := fun opp => cl231 opp arg2
  have u32 : ¬ P 118 := fun opp => cl648 opp arg0 arg1
  have u33 : ¬ P 191 := fun opp => cl667 opp u32 arg2
  have u34 : ¬ P 192 := fun opp => cl668 opp u32 arg2
  have u35 : P 190 := Classical.byContradiction fun opp => cl15 opp u33 u34 arg1 arg0
  have u36 : ¬ P 275 := fun opp => cl196 u35 opp
  have u37 : ¬ P 280 := fun opp => cl198 u35 opp
  have u38 : ¬ P 281 := fun opp => cl247 u35 opp
  have u39 : P 279 := Classical.byContradiction fun opp => cl666 u36 opp arg0 arg1 arg2
  have u40 : ¬ P 38 := fun opp => cl253 opp u39
  have u41 : ¬ P 42 := fun opp => cl259 opp u39
  have u42 : ¬ P 46 := fun opp => cl261 opp u39
  have u43 : ¬ P 126 := fun opp => cl417 opp u39
  have u44 : P 43 := Classical.byContradiction fun opp => cl7 u14 u13 u12 u11 u10 u9 u8 u7 u40 u4 u6 u5 u41 opp u3 u2 u42 u31 u1 u0
  have u45 : ¬ P 283 := fun opp => cl515 u44 u30 opp u43
  have u46 : ¬ P 123 := fun opp => cl223 u44 opp
  have u47 : ¬ P 119 := fun opp => cl408 u44 opp
  have u48 : P 282 := Classical.byContradiction fun opp => cl21 u37 u38 opp u45 u15
  have u49 : P 122 := Classical.byContradiction fun opp => cl11 u29 u28 u27 u26 u25 u24 u23 u22 u32 u47 u21 u20 opp u46 u19 u18 u43 u30 u17 u16
  exact cl351 u49 u48

private theorem rup670 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl258 : Clause258 P)
    (cl231 : Clause231 P)
    (cl192 : Clause192 P)
    (cl335 : Clause335 P)
    (cl413 : Clause413 P)
    (cl7 : Clause7 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl645 : Clause645 P) : Clause670 P := by
  intro arg0 arg1
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 127 := fun opp => cl258 arg1 opp
  have u16 : ¬ P 47 := fun opp => cl231 opp arg1
  have u17 : ¬ P 46 := fun opp => cl192 opp arg0
  have u18 : ¬ P 42 := fun opp => cl335 opp arg0
  have u19 : ¬ P 38 := fun opp => cl413 opp arg0
  have u20 : P 43 := Classical.byContradiction fun opp => cl7 u14 u13 u12 u11 u10 u9 u8 u7 u19 u4 u6 u5 u18 opp u3 u2 u17 u16 u1 u0
  have u21 : ¬ P 123 := fun opp => cl223 u20 opp
  have u22 : ¬ P 119 := fun opp => cl408 u20 opp
  exact cl645 arg0 u15 u21 u22

private theorem rup671 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl582 : Clause582 P)
    (cl326 : Clause326 P)
    (cl623 : Clause623 P)
    (cl605 : Clause605 P)
    (cl635 : Clause635 P)
    (cl182 : Clause182 P)
    (cl382 : Clause382 P)
    (cl538 : Clause538 P)
    (cl2 : Clause2 P)
    (cl396 : Clause396 P)
    (cl397 : Clause397 P)
    (cl4 : Clause4 P) : Clause671 P := by
  intro arg0 arg1
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 19 := fun opp => cl582 opp
  have u2 : ¬ P 279 := fun opp => cl326 arg1 opp
  have u3 : ¬ P 275 := fun opp => cl623 arg1 opp
  have u4 : ¬ P 7 := fun opp => cl605 arg1 u3 u2 opp
  have u5 : ¬ P 17 := fun opp => cl635 arg1 opp u2 u3
  have u6 : ¬ P 6 := fun opp => cl182 opp arg0
  have u7 : ¬ P 8 := fun opp => cl382 opp arg0
  have u8 : ¬ P 18 := fun opp => cl538 opp arg0
  have u9 : P 5 := Classical.byContradiction fun opp => cl2 opp u6 u4 u7 u0
  have u10 : ¬ P 15 := fun opp => cl396 u9 opp
  have u11 : ¬ P 16 := fun opp => cl397 u9 opp
  exact cl4 u10 u11 u5 u8 u1

private theorem rup672 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl584 : Clause584 P)
    (cl583 : Clause583 P)
    (cl231 : Clause231 P)
    (cl670 : Clause670 P)
    (cl669 : Clause669 P)
    (cl191 : Clause191 P)
    (cl324 : Clause324 P)
    (cl325 : Clause325 P)
    (cl326 : Clause326 P)
    (cl623 : Clause623 P)
    (cl20 : Clause20 P)
    (cl365 : Clause365 P)
    (cl366 : Clause366 P)
    (cl7 : Clause7 P)
    (cl188 : Clause188 P)
    (cl671 : Clause671 P)
    (cl524 : Clause524 P)
    (cl579 : Clause579 P)
    (cl571 : Clause571 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl575 : Clause575 P)
    (cl3 : Clause3 P)
    (cl425 : Clause425 P)
    (cl431 : Clause431 P)
    (cl1 : Clause1 P) : Clause672 P := by
  intro arg0
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 9 := fun opp => cl584 opp
  have u16 : ¬ P 4 := fun opp => cl583 opp
  have u17 : ¬ P 47 := fun opp => cl231 opp arg0
  have u18 : ¬ P 194 := fun opp => cl670 opp arg0
  have u19 : P 193 := Classical.byContradiction fun opp => cl669 u18 opp arg0
  have u20 : ¬ P 46 := fun opp => cl191 opp u19
  have u21 : ¬ P 277 := fun opp => cl324 u19 opp
  have u22 : ¬ P 278 := fun opp => cl325 u19 opp
  have u23 : ¬ P 279 := fun opp => cl326 u19 opp
  have u24 : ¬ P 275 := fun opp => cl623 u19 opp
  have u25 : P 276 := Classical.byContradiction fun opp => cl20 u24 opp u21 u22 u23
  have u26 : ¬ P 38 := fun opp => cl365 opp u25
  have u27 : ¬ P 42 := fun opp => cl366 opp u25
  have u28 : P 43 := Classical.byContradiction fun opp => cl7 u14 u13 u12 u11 u10 u9 u8 u7 u26 u4 u6 u5 u27 opp u3 u2 u20 u17 u1 u0
  have u29 : ¬ P 14 := fun opp => cl188 opp u28
  have u30 : ¬ P 11 := fun opp => cl671 opp u19
  have u31 : ¬ P 6 := fun opp => cl524 opp u29
  have u32 : P 5 := Classical.byContradiction fun opp => cl579 opp u30 u16 u15 u29
  have u33 : ¬ P 10 := fun opp => cl571 opp u21 u31
  have u34 : ¬ P 0 := fun opp => cl180 opp u32
  have u35 : ¬ P 1 := fun opp => cl392 opp u32
  have u36 : ¬ P 13 := fun opp => cl575 opp u35 u34 u16
  have u37 : P 12 := Classical.byContradiction fun opp => cl3 u33 u30 opp u36 u29
  have u38 : ¬ P 2 := fun opp => cl425 opp u37
  have u39 : ¬ P 3 := fun opp => cl431 opp u37
  exact cl1 u34 u35 u38 u39 u16

private theorem rup673 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl392 : Clause392 P)
    (cl180 : Clause180 P)
    (cl425 : Clause425 P)
    (cl431 : Clause431 P)
    (cl1 : Clause1 P) : Clause673 P := by
  intro arg0 arg1
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 1 := fun opp => cl392 opp arg1
  have u2 : ¬ P 0 := fun opp => cl180 opp arg1
  have u3 : ¬ P 2 := fun opp => cl425 opp arg0
  have u4 : ¬ P 3 := fun opp => cl431 opp arg0
  exact cl1 u2 u1 u3 u4 u0

private theorem rup674 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl324 : Clause324 P)
    (cl623 : Clause623 P)
    (cl326 : Clause326 P)
    (cl325 : Clause325 P)
    (cl20 : Clause20 P)
    (cl366 : Clause366 P)
    (cl365 : Clause365 P)
    (cl191 : Clause191 P)
    (cl188 : Clause188 P)
    (cl193 : Clause193 P)
    (cl7 : Clause7 P) : Clause674 P := by
  intro arg0 arg1
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 277 := fun opp => cl324 arg1 opp
  have u16 : ¬ P 275 := fun opp => cl623 arg1 opp
  have u17 : ¬ P 279 := fun opp => cl326 arg1 opp
  have u18 : ¬ P 278 := fun opp => cl325 arg1 opp
  have u19 : P 276 := Classical.byContradiction fun opp => cl20 u16 opp u15 u18 u17
  have u20 : ¬ P 42 := fun opp => cl366 opp u19
  have u21 : ¬ P 38 := fun opp => cl365 opp u19
  have u22 : ¬ P 46 := fun opp => cl191 opp arg1
  have u23 : ¬ P 43 := fun opp => cl188 arg0 opp
  have u24 : ¬ P 47 := fun opp => cl193 arg0 opp
  exact cl7 u14 u13 u12 u11 u10 u9 u8 u7 u21 u4 u6 u5 u20 u23 u3 u2 u22 u24 u1 u0

private theorem rup675 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl583 : Clause583 P)
    (cl324 : Clause324 P)
    (cl671 : Clause671 P)
    (cl674 : Clause674 P)
    (cl524 : Clause524 P)
    (cl579 : Clause579 P)
    (cl571 : Clause571 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl673 : Clause673 P)
    (cl575 : Clause575 P)
    (cl3 : Clause3 P) : Clause675 P := by
  intro arg0
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 4 := fun opp => cl583 opp
  have u2 : ¬ P 277 := fun opp => cl324 arg0 opp
  have u3 : ¬ P 11 := fun opp => cl671 opp arg0
  have u4 : ¬ P 14 := fun opp => cl674 opp arg0
  have u5 : ¬ P 6 := fun opp => cl524 opp u4
  have u6 : P 5 := Classical.byContradiction fun opp => cl579 opp u3 u1 u0 u4
  have u7 : ¬ P 10 := fun opp => cl571 opp u2 u5
  have u8 : ¬ P 0 := fun opp => cl180 opp u6
  have u9 : ¬ P 1 := fun opp => cl392 opp u6
  have u10 : ¬ P 12 := fun opp => cl673 opp u6
  have u11 : ¬ P 13 := fun opp => cl575 opp u9 u8 u1
  exact cl3 u7 u3 u10 u11 u4

private theorem rup676 (P : Nat → Prop)
    (cl583 : Clause583 P)
    (cl584 : Clause584 P)
    (cl579 : Clause579 P)
    (cl180 : Clause180 P)
    (cl392 : Clause392 P)
    (cl395 : Clause395 P)
    (cl673 : Clause673 P)
    (cl575 : Clause575 P)
    (cl3 : Clause3 P) : Clause676 P := by
  intro arg0 arg1
  have u0 : ¬ P 4 := fun opp => cl583 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : P 5 := Classical.byContradiction fun opp => cl579 opp arg1 u0 u1 arg0
  have u3 : ¬ P 0 := fun opp => cl180 opp u2
  have u4 : ¬ P 1 := fun opp => cl392 opp u2
  have u5 : ¬ P 10 := fun opp => cl395 u2 opp
  have u6 : ¬ P 12 := fun opp => cl673 opp u2
  have u7 : ¬ P 13 := fun opp => cl575 opp u4 u3 u0
  exact cl3 u5 arg1 u6 u7 arg0

private theorem rup677 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl253 : Clause253 P)
    (cl300 : Clause300 P)
    (cl413 : Clause413 P)
    (cl659 : Clause659 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P) : Clause677 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 279 := fun opp => cl253 arg0 opp
  have u2 : ¬ P 192 := fun opp => cl300 arg0 opp
  have u3 : ¬ P 194 := fun opp => cl413 arg0 opp
  have u4 : P 275 := Classical.byContradiction fun opp => cl659 arg0 arg1 opp u1 u3 u0
  have u5 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u2 u0 u3
  exact cl196 u5 u4

private theorem rup678 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl187 : Clause187 P)
    (cl259 : Clause259 P)
    (cl335 : Clause335 P)
    (cl660 : Clause660 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P) : Clause678 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 192 := fun opp => cl187 arg0 opp
  have u2 : ¬ P 279 := fun opp => cl259 arg0 opp
  have u3 : ¬ P 194 := fun opp => cl335 arg0 opp
  have u4 : P 275 := Classical.byContradiction fun opp => cl660 arg0 arg1 opp u2 u3 u0
  have u5 : P 190 := Classical.byContradiction fun opp => cl15 opp arg1 u1 u0 u3
  exact cl196 u5 u4

private theorem rup679 (P : Nat → Prop)
    (cl75 : Clause75 P)
    (cl74 : Clause74 P)
    (cl59 : Clause59 P)
    (cl58 : Clause58 P)
    (cl657 : Clause657 P)
    (cl43 : Clause43 P)
    (cl42 : Clause42 P)
    (cl29 : Clause29 P)
    (cl28 : Clause28 P)
    (cl27 : Clause27 P)
    (cl26 : Clause26 P)
    (cl25 : Clause25 P)
    (cl24 : Clause24 P)
    (cl23 : Clause23 P)
    (cl22 : Clause22 P)
    (cl675 : Clause675 P)
    (cl188 : Clause188 P)
    (cl193 : Clause193 P)
    (cl536 : Clause536 P)
    (cl677 : Clause677 P)
    (cl678 : Clause678 P)
    (cl7 : Clause7 P)
    (cl192 : Clause192 P)
    (cl261 : Clause261 P)
    (cl420 : Clause420 P)
    (cl661 : Clause661 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P) : Clause679 P := by
  intro arg0
  have u0 : ¬ P 49 := fun opp => cl75 opp
  have u1 : ¬ P 48 := fun opp => cl74 opp
  have u2 : ¬ P 45 := fun opp => cl59 opp
  have u3 : ¬ P 44 := fun opp => cl58 opp
  have u4 : ¬ P 39 := fun opp => cl657 opp
  have u5 : ¬ P 41 := fun opp => cl43 opp
  have u6 : ¬ P 40 := fun opp => cl42 opp
  have u7 : ¬ P 37 := fun opp => cl29 opp
  have u8 : ¬ P 36 := fun opp => cl28 opp
  have u9 : ¬ P 35 := fun opp => cl27 opp
  have u10 : ¬ P 34 := fun opp => cl26 opp
  have u11 : ¬ P 33 := fun opp => cl25 opp
  have u12 : ¬ P 32 := fun opp => cl24 opp
  have u13 : ¬ P 31 := fun opp => cl23 opp
  have u14 : ¬ P 30 := fun opp => cl22 opp
  have u15 : ¬ P 193 := fun opp => cl675 opp
  have u16 : ¬ P 43 := fun opp => cl188 arg0 opp
  have u17 : ¬ P 47 := fun opp => cl193 arg0 opp
  have u18 : ¬ P 191 := fun opp => cl536 opp arg0 u4
  have u19 : ¬ P 38 := fun opp => cl677 opp u18
  have u20 : ¬ P 42 := fun opp => cl678 opp u18
  have u21 : P 46 := Classical.byContradiction fun opp => cl7 u14 u13 u12 u11 u10 u9 u8 u7 u19 u4 u6 u5 u20 u16 u3 u2 opp u17 u1 u0
  have u22 : ¬ P 194 := fun opp => cl192 u21 opp
  have u23 : ¬ P 279 := fun opp => cl261 u21 opp
  have u24 : ¬ P 192 := fun opp => cl420 u21 opp
  have u25 : P 275 := Classical.byContradiction fun opp => cl661 u16 opp u23 u22 u15 u17
  have u26 : P 190 := Classical.byContradiction fun opp => cl15 opp u18 u24 u15 u22
  exact cl196 u26 u25

private theorem rup680 (P : Nat → Prop)
    (cl679 : Clause679 P)
    (cl524 : Clause524 P) : Clause680 P := by
  intro arg0
  have u0 : ¬ P 14 := fun opp => cl679 opp
  exact cl524 arg0 u0

private theorem rup681 (P : Nat → Prop)
    (cl679 : Clause679 P)
    (cl676 : Clause676 P) : Clause681 P := by
  intro arg0
  have u0 : ¬ P 14 := fun opp => cl679 opp
  exact cl676 u0 arg0

private theorem rup682 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl195 : Clause195 P) : Clause682 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl195 u0 arg0

private theorem rup683 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl239 : Clause239 P) : Clause683 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl239 u0 arg0

private theorem rup684 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl240 : Clause240 P) : Clause684 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl240 u0 arg0

private theorem rup685 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl294 : Clause294 P) : Clause685 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl294 u0 arg0

private theorem rup686 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl295 : Clause295 P) : Clause686 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl295 u0 arg0

private theorem rup687 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl342 : Clause342 P) : Clause687 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl342 u0 arg0

private theorem rup688 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl382 : Clause382 P) : Clause688 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl382 arg0 u0

private theorem rup689 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl538 : Clause538 P) : Clause689 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl538 arg0 u0

private theorem rup690 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl22 : Clause22 P)
    (cl23 : Clause23 P)
    (cl24 : Clause24 P)
    (cl25 : Clause25 P)
    (cl26 : Clause26 P)
    (cl27 : Clause27 P)
    (cl28 : Clause28 P)
    (cl29 : Clause29 P)
    (cl42 : Clause42 P)
    (cl43 : Clause43 P)
    (cl657 : Clause657 P)
    (cl58 : Clause58 P)
    (cl59 : Clause59 P)
    (cl74 : Clause74 P)
    (cl75 : Clause75 P)
    (cl658 : Clause658 P)
    (cl677 : Clause677 P)
    (cl678 : Clause678 P)
    (cl7 : Clause7 P)
    (cl192 : Clause192 P)
    (cl261 : Clause261 P)
    (cl420 : Clause420 P)
    (cl661 : Clause661 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P) : Clause690 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 30 := fun opp => cl22 opp
  have u2 : ¬ P 31 := fun opp => cl23 opp
  have u3 : ¬ P 32 := fun opp => cl24 opp
  have u4 : ¬ P 33 := fun opp => cl25 opp
  have u5 : ¬ P 34 := fun opp => cl26 opp
  have u6 : ¬ P 35 := fun opp => cl27 opp
  have u7 : ¬ P 36 := fun opp => cl28 opp
  have u8 : ¬ P 37 := fun opp => cl29 opp
  have u9 : ¬ P 40 := fun opp => cl42 opp
  have u10 : ¬ P 41 := fun opp => cl43 opp
  have u11 : ¬ P 39 := fun opp => cl657 opp
  have u12 : ¬ P 44 := fun opp => cl58 opp
  have u13 : ¬ P 45 := fun opp => cl59 opp
  have u14 : ¬ P 48 := fun opp => cl74 opp
  have u15 : ¬ P 49 := fun opp => cl75 opp
  have u16 : ¬ P 191 := fun opp => cl658 opp arg0 arg1
  have u17 : ¬ P 38 := fun opp => cl677 opp u16
  have u18 : ¬ P 42 := fun opp => cl678 opp u16
  have u19 : P 46 := Classical.byContradiction fun opp => cl7 u1 u2 u3 u4 u5 u6 u7 u8 u17 u11 u9 u10 u18 arg0 u12 u13 opp arg1 u14 u15
  have u20 : ¬ P 194 := fun opp => cl192 u19 opp
  have u21 : ¬ P 279 := fun opp => cl261 u19 opp
  have u22 : ¬ P 192 := fun opp => cl420 u19 opp
  have u23 : P 275 := Classical.byContradiction fun opp => cl661 arg0 opp u21 u20 u0 arg1
  have u24 : P 190 := Classical.byContradiction fun opp => cl15 opp u16 u22 u0 u20
  exact cl196 u24 u23

private theorem rup691 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl260 : Clause260 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl645 : Clause645 P)
    (cl648 : Clause648 P)
    (cl664 : Clause664 P)
    (cl189 : Clause189 P)
    (cl224 : Clause224 P)
    (cl261 : Clause261 P)
    (cl542 : Clause542 P)
    (cl593 : Clause593 P)
    (cl196 : Clause196 P)
    (cl588 : Clause588 P)
    (cl20 : Clause20 P) : Clause691 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 127 := fun opp => cl260 arg1 opp
  have u2 : ¬ P 123 := fun opp => cl223 arg1 opp
  have u3 : ¬ P 119 := fun opp => cl408 arg1 opp
  have u4 : ¬ P 194 := fun opp => cl645 opp u1 u2 u3
  have u5 : ¬ P 118 := fun opp => cl648 opp u4 u0
  have u6 : ¬ P 192 := fun opp => cl664 opp arg1 u5 u1
  have u7 : ¬ P 191 := fun opp => cl189 arg0 opp
  have u8 : ¬ P 277 := fun opp => cl224 arg0 opp
  have u9 : ¬ P 279 := fun opp => cl261 arg0 opp
  have u10 : P 190 := Classical.byContradiction fun opp => cl542 arg0 opp u6 u0
  have u11 : ¬ P 276 := fun opp => cl593 opp u0 u7 u4
  have u12 : ¬ P 275 := fun opp => cl196 u10 opp
  have u13 : ¬ P 278 := fun opp => cl588 opp u10
  exact cl20 u12 u11 u8 u13 u9

private theorem rup692 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl247 : Clause247 P)
    (cl198 : Clause198 P)
    (cl408 : Clause408 P)
    (cl260 : Clause260 P)
    (cl223 : Clause223 P)
    (cl199 : Clause199 P)
    (cl647 : Clause647 P)
    (cl21 : Clause21 P)
    (cl232 : Clause232 P) : Clause692 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 281 := fun opp => cl247 arg1 opp
  have u2 : ¬ P 280 := fun opp => cl198 arg1 opp
  have u3 : ¬ P 119 := fun opp => cl408 arg2 opp
  have u4 : ¬ P 127 := fun opp => cl260 arg2 opp
  have u5 : ¬ P 123 := fun opp => cl223 arg2 opp
  have u6 : ¬ P 282 := fun opp => cl199 arg0 opp
  have u7 : P 126 := Classical.byContradiction fun opp => cl647 arg0 opp u4 u5 u3
  have u8 : P 283 := Classical.byContradiction fun opp => cl21 u2 u1 u6 opp u0
  exact cl232 u7 u8

private theorem rup693 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl561 : Clause561 P)
    (cl260 : Clause260 P)
    (cl223 : Clause223 P)
    (cl408 : Clause408 P)
    (cl645 : Clause645 P)
    (cl648 : Clause648 P)
    (cl664 : Clause664 P)
    (cl593 : Clause593 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl588 : Clause588 P)
    (cl692 : Clause692 P)
    (cl20 : Clause20 P)
    (cl417 : Clause417 P)
    (cl515 : Clause515 P)
    (cl11 : Clause11 P)
    (cl21 : Clause21 P)
    (cl351 : Clause351 P) : Clause693 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 129 := fun opp => cl41 opp
  have u2 : ¬ P 128 := fun opp => cl40 opp
  have u3 : ¬ P 125 := fun opp => cl107 opp
  have u4 : ¬ P 124 := fun opp => cl106 opp
  have u5 : ¬ P 121 := fun opp => cl39 opp
  have u6 : ¬ P 120 := fun opp => cl38 opp
  have u7 : ¬ P 117 := fun opp => cl37 opp
  have u8 : ¬ P 116 := fun opp => cl36 opp
  have u9 : ¬ P 115 := fun opp => cl35 opp
  have u10 : ¬ P 114 := fun opp => cl34 opp
  have u11 : ¬ P 113 := fun opp => cl33 opp
  have u12 : ¬ P 112 := fun opp => cl32 opp
  have u13 : ¬ P 111 := fun opp => cl31 opp
  have u14 : ¬ P 110 := fun opp => cl30 opp
  have u15 : ¬ P 284 := fun opp => cl561 opp
  have u16 : ¬ P 127 := fun opp => cl260 arg1 opp
  have u17 : ¬ P 123 := fun opp => cl223 arg1 opp
  have u18 : ¬ P 119 := fun opp => cl408 arg1 opp
  have u19 : ¬ P 194 := fun opp => cl645 opp u16 u17 u18
  have u20 : ¬ P 118 := fun opp => cl648 opp u19 u0
  have u21 : ¬ P 192 := fun opp => cl664 opp arg1 u20 u16
  have u22 : ¬ P 276 := fun opp => cl593 opp u0 arg0 u19
  have u23 : P 190 := Classical.byContradiction fun opp => cl15 opp arg0 u21 u0 u19
  have u24 : ¬ P 275 := fun opp => cl196 u23 opp
  have u25 : ¬ P 280 := fun opp => cl198 u23 opp
  have u26 : ¬ P 281 := fun opp => cl247 u23 opp
  have u27 : ¬ P 278 := fun opp => cl588 opp u23
  have u28 : ¬ P 277 := fun opp => cl692 opp u23 arg1
  have u29 : P 279 := Classical.byContradiction fun opp => cl20 u24 u22 u28 u27 opp
  have u30 : ¬ P 126 := fun opp => cl417 opp u29
  have u31 : ¬ P 283 := fun opp => cl515 arg1 u16 opp u30
  have u32 : P 122 := Classical.byContradiction fun opp => cl11 u14 u13 u12 u11 u10 u9 u8 u7 u20 u18 u6 u5 opp u17 u4 u3 u30 u16 u2 u1
  have u33 : P 282 := Classical.byContradiction fun opp => cl21 u25 u26 opp u31 u15
  exact cl351 u32 u33

private theorem rup694 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl223 : Clause223 P)
    (cl260 : Clause260 P)
    (cl408 : Clause408 P)
    (cl645 : Clause645 P)
    (cl648 : Clause648 P)
    (cl693 : Clause693 P)
    (cl270 : Clause270 P)
    (cl356 : Clause356 P)
    (cl11 : Clause11 P) : Clause694 P := by
  intro arg0
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 129 := fun opp => cl41 opp
  have u2 : ¬ P 128 := fun opp => cl40 opp
  have u3 : ¬ P 125 := fun opp => cl107 opp
  have u4 : ¬ P 124 := fun opp => cl106 opp
  have u5 : ¬ P 121 := fun opp => cl39 opp
  have u6 : ¬ P 120 := fun opp => cl38 opp
  have u7 : ¬ P 117 := fun opp => cl37 opp
  have u8 : ¬ P 116 := fun opp => cl36 opp
  have u9 : ¬ P 115 := fun opp => cl35 opp
  have u10 : ¬ P 114 := fun opp => cl34 opp
  have u11 : ¬ P 113 := fun opp => cl33 opp
  have u12 : ¬ P 112 := fun opp => cl32 opp
  have u13 : ¬ P 111 := fun opp => cl31 opp
  have u14 : ¬ P 110 := fun opp => cl30 opp
  have u15 : ¬ P 123 := fun opp => cl223 arg0 opp
  have u16 : ¬ P 127 := fun opp => cl260 arg0 opp
  have u17 : ¬ P 119 := fun opp => cl408 arg0 opp
  have u18 : ¬ P 194 := fun opp => cl645 opp u16 u15 u17
  have u19 : ¬ P 118 := fun opp => cl648 opp u18 u0
  have u20 : P 191 := Classical.byContradiction fun opp => cl693 opp arg0
  have u21 : ¬ P 122 := fun opp => cl270 opp u20
  have u22 : ¬ P 126 := fun opp => cl356 opp u20
  exact cl11 u14 u13 u12 u11 u10 u9 u8 u7 u19 u17 u6 u5 u21 u15 u4 u3 u22 u16 u2 u1

private theorem rup695 (P : Nat → Prop)
    (cl694 : Clause694 P)
    (cl690 : Clause690 P) : Clause695 P := by
  intro arg0
  have u0 : ¬ P 43 := fun opp => cl694 opp
  exact cl690 u0 arg0

private theorem rup696 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl225 : Clause225 P) : Clause696 P := by
  intro arg0
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl225 u0 arg0

private theorem rup697 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl230 : Clause230 P) : Clause697 P := by
  intro arg0
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl230 u0 arg0

private theorem rup698 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl246 : Clause246 P) : Clause698 P := by
  intro arg0
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl246 u0 arg0

private theorem rup699 (P : Nat → Prop)
    (cl76 : Clause76 P)
    (cl77 : Clause77 P)
    (cl78 : Clause78 P)
    (cl79 : Clause79 P)
    (cl80 : Clause80 P)
    (cl81 : Clause81 P)
    (cl82 : Clause82 P)
    (cl83 : Clause83 P)
    (cl167 : Clause167 P)
    (cl168 : Clause168 P)
    (cl171 : Clause171 P)
    (cl172 : Clause172 P)
    (cl584 : Clause584 P)
    (cl680 : Clause680 P)
    (cl583 : Clause583 P)
    (cl551 : Clause551 P)
    (cl522 : Clause522 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl16 : Clause16 P) : Clause699 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 195 := fun opp => cl76 opp
  have u1 : ¬ P 196 := fun opp => cl77 opp
  have u2 : ¬ P 197 := fun opp => cl78 opp
  have u3 : ¬ P 198 := fun opp => cl79 opp
  have u4 : ¬ P 199 := fun opp => cl80 opp
  have u5 : ¬ P 200 := fun opp => cl81 opp
  have u6 : ¬ P 201 := fun opp => cl82 opp
  have u7 : ¬ P 202 := fun opp => cl83 opp
  have u8 : ¬ P 205 := fun opp => cl167 opp
  have u9 : ¬ P 206 := fun opp => cl168 opp
  have u10 : ¬ P 213 := fun opp => cl171 opp
  have u11 : ¬ P 214 := fun opp => cl172 opp
  have u12 : ¬ P 9 := fun opp => cl584 opp
  have u13 : ¬ P 6 := fun opp => cl680 opp
  have u14 : ¬ P 4 := fun opp => cl583 opp
  have u15 : ¬ P 5 := fun opp => cl551 opp arg3 arg2 arg0 arg4 arg5 arg1
  have u16 : P 0 := Classical.byContradiction fun opp => cl522 u13 opp u14 u15 u12
  have u17 : ¬ P 209 := fun opp => cl204 u16 opp
  have u18 : ¬ P 210 := fun opp => cl205 u16 opp
  exact cl16 u0 u1 u2 u3 u4 u5 u6 u7 arg4 arg0 u8 u9 arg5 arg2 u17 u18 arg1 arg3 u10 u11

private theorem rup700 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl356 : Clause356 P)
    (cl270 : Clause270 P)
    (cl249 : Clause249 P)
    (cl251 : Clause251 P)
    (cl252 : Clause252 P)
    (cl262 : Clause262 P)
    (cl263 : Clause263 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl266 : Clause266 P)
    (cl267 : Clause267 P)
    (cl8 : Clause8 P)
    (cl348 : Clause348 P)
    (cl11 : Clause11 P)
    (cl203 : Clause203 P)
    (cl277 : Clause277 P)
    (cl446 : Clause446 P)
    (cl467 : Clause467 P)
    (cl17 : Clause17 P)
    (cl242 : Clause242 P)
    (cl699 : Clause699 P) : Clause700 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 67 := fun opp => cl672 opp
  have u3 : ¬ P 65 := fun opp => cl90 opp
  have u4 : ¬ P 64 := fun opp => cl89 opp
  have u5 : ¬ P 63 := fun opp => cl697 opp
  have u6 : ¬ P 61 := fun opp => cl166 opp
  have u7 : ¬ P 60 := fun opp => cl165 opp
  have u8 : ¬ P 51 := fun opp => cl163 opp
  have u9 : ¬ P 53 := fun opp => cl126 opp
  have u10 : ¬ P 57 := fun opp => cl88 opp
  have u11 : ¬ P 56 := fun opp => cl87 opp
  have u12 : ¬ P 55 := fun opp => cl86 opp
  have u13 : ¬ P 54 := fun opp => cl85 opp
  have u14 : ¬ P 52 := fun opp => cl125 opp
  have u15 : ¬ P 50 := fun opp => cl84 opp
  have u16 : ¬ P 129 := fun opp => cl41 opp
  have u17 : ¬ P 128 := fun opp => cl40 opp
  have u18 : ¬ P 125 := fun opp => cl107 opp
  have u19 : ¬ P 124 := fun opp => cl106 opp
  have u20 : ¬ P 127 := fun opp => cl698 opp
  have u21 : ¬ P 121 := fun opp => cl39 opp
  have u22 : ¬ P 120 := fun opp => cl38 opp
  have u23 : ¬ P 117 := fun opp => cl37 opp
  have u24 : ¬ P 116 := fun opp => cl36 opp
  have u25 : ¬ P 115 := fun opp => cl35 opp
  have u26 : ¬ P 114 := fun opp => cl34 opp
  have u27 : ¬ P 113 := fun opp => cl33 opp
  have u28 : ¬ P 112 := fun opp => cl32 opp
  have u29 : ¬ P 111 := fun opp => cl31 opp
  have u30 : ¬ P 110 := fun opp => cl30 opp
  have u31 : ¬ P 234 := fun opp => cl175 opp
  have u32 : ¬ P 233 := fun opp => cl174 opp
  have u33 : ¬ P 230 := fun opp => cl173 opp
  have u34 : ¬ P 229 := fun opp => cl154 opp
  have u35 : ¬ P 226 := fun opp => cl153 opp
  have u36 : ¬ P 225 := fun opp => cl152 opp
  have u37 : ¬ P 220 := fun opp => cl164 opp
  have u38 : ¬ P 222 := fun opp => cl128 opp
  have u39 : ¬ P 221 := fun opp => cl127 opp
  have u40 : ¬ P 219 := fun opp => cl122 opp
  have u41 : ¬ P 218 := fun opp => cl121 opp
  have u42 : ¬ P 217 := fun opp => cl120 opp
  have u43 : ¬ P 216 := fun opp => cl119 opp
  have u44 : ¬ P 215 := fun opp => cl118 opp
  have u45 : ¬ P 126 := fun opp => cl356 opp arg1
  have u46 : ¬ P 122 := fun opp => cl270 opp arg1
  have u47 : ¬ P 58 := fun opp => cl249 opp arg0
  have u48 : ¬ P 62 := fun opp => cl251 opp arg0
  have u49 : ¬ P 66 := fun opp => cl252 opp arg0
  have u50 : ¬ P 203 := fun opp => cl262 opp arg0
  have u51 : ¬ P 223 := fun opp => cl263 opp arg0
  have u52 : ¬ P 227 := fun opp => cl264 opp arg0
  have u53 : ¬ P 231 := fun opp => cl265 opp arg0
  have u54 : ¬ P 207 := fun opp => cl266 opp arg0
  have u55 : ¬ P 211 := fun opp => cl267 opp arg0
  have u56 : P 59 := Classical.byContradiction fun opp => cl8 u15 u8 u14 u9 u13 u12 u11 u10 u47 opp u7 u6 u48 u5 u4 u3 u49 u2 u1 u0
  have u57 : ¬ P 119 := fun opp => cl348 u56 opp
  have u58 : P 123 := Classical.byContradiction fun opp => cl11 u30 u29 u28 u27 u26 u25 u24 u23 arg2 u57 u22 u21 u46 opp u19 u18 u45 u20 u17 u16
  have u59 : ¬ P 208 := fun opp => cl203 u58 opp
  have u60 : ¬ P 228 := fun opp => cl277 u58 opp
  have u61 : ¬ P 212 := fun opp => cl446 u56 u58 opp
  have u62 : ¬ P 232 := fun opp => cl467 u56 u58 opp
  have u63 : P 224 := Classical.byContradiction fun opp => cl17 u44 u43 u42 u41 u40 u37 u39 u38 u51 opp u36 u35 u52 u60 u34 u33 u53 u62 u32 u31
  have u64 : ¬ P 204 := fun opp => cl242 opp u63
  exact cl699 u64 u55 u59 u61 u50 u54

private theorem rup701 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl292 : Clause292 P)
    (cl625 : Clause625 P) : Clause701 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u1 : ¬ P 162 := fun opp => cl292 arg0 opp
  exact cl625 arg0 u1 arg1 arg2 arg3 u0

private theorem rup702 (P : Nat → Prop)
    (cl584 : Clause584 P)
    (cl680 : Clause680 P)
    (cl583 : Clause583 P)
    (cl464 : Clause464 P)
    (cl492 : Clause492 P)
    (cl522 : Clause522 P) : Clause702 P := by
  intro arg0 arg1
  have u0 : ¬ P 9 := fun opp => cl584 opp
  have u1 : ¬ P 6 := fun opp => cl680 opp
  have u2 : ¬ P 4 := fun opp => cl583 opp
  have u3 : ¬ P 0 := fun opp => cl464 opp arg1 arg0
  have u4 : ¬ P 5 := fun opp => cl492 opp arg1 arg0
  exact cl522 u1 u3 u2 u4 u0

private theorem rup703 (P : Nat → Prop)
    (cl147 : Clause147 P)
    (cl146 : Clause146 P)
    (cl686 : Clause686 P)
    (cl685 : Clause685 P)
    (cl145 : Clause145 P)
    (cl144 : Clause144 P)
    (cl178 : Clause178 P)
    (cl149 : Clause149 P)
    (cl143 : Clause143 P)
    (cl142 : Clause142 P)
    (cl148 : Clause148 P)
    (cl141 : Clause141 P)
    (cl140 : Clause140 P)
    (cl139 : Clause139 P)
    (cl298 : Clause298 P)
    (cl412 : Clause412 P)
    (cl13 : Clause13 P)
    (cl702 : Clause702 P) : Clause703 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 169 := fun opp => cl147 opp
  have u1 : ¬ P 168 := fun opp => cl146 opp
  have u2 : ¬ P 165 := fun opp => cl686 opp
  have u3 : ¬ P 164 := fun opp => cl685 opp
  have u4 : ¬ P 161 := fun opp => cl145 opp
  have u5 : ¬ P 160 := fun opp => cl144 opp
  have u6 : ¬ P 155 := fun opp => cl178 opp
  have u7 : ¬ P 153 := fun opp => cl149 opp
  have u8 : ¬ P 157 := fun opp => cl143 opp
  have u9 : ¬ P 156 := fun opp => cl142 opp
  have u10 : ¬ P 152 := fun opp => cl148 opp
  have u11 : ¬ P 154 := fun opp => cl141 opp
  have u12 : ¬ P 151 := fun opp => cl140 opp
  have u13 : ¬ P 150 := fun opp => cl139 opp
  have u14 : ¬ P 162 := fun opp => cl298 arg0 opp
  have u15 : ¬ P 166 := fun opp => cl412 arg0 opp
  have u16 : P 158 := Classical.byContradiction fun opp => cl13 u13 u12 u10 u7 u11 u6 u9 u8 opp arg1 u5 u4 u14 arg3 u3 u2 u15 arg2 u1 u0
  exact cl702 u16 arg0

private theorem rup704 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl681 : Clause681 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl463 : Clause463 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl468 : Clause468 P)
    (cl485 : Clause485 P)
    (cl478 : Clause478 P)
    (cl701 : Clause701 P)
    (cl703 : Clause703 P)
    (cl8 : Clause8 P)
    (cl299 : Clause299 P)
    (cl465 : Clause465 P)
    (cl466 : Clause466 P)
    (cl19 : Clause19 P) : Clause704 P := by
  intro arg0 arg1 arg2
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 69 := fun opp => cl97 opp
  have u2 : ¬ P 68 := fun opp => cl96 opp
  have u3 : ¬ P 67 := fun opp => cl672 opp
  have u4 : ¬ P 65 := fun opp => cl90 opp
  have u5 : ¬ P 64 := fun opp => cl89 opp
  have u6 : ¬ P 63 := fun opp => cl697 opp
  have u7 : ¬ P 61 := fun opp => cl166 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 51 := fun opp => cl163 opp
  have u10 : ¬ P 53 := fun opp => cl126 opp
  have u11 : ¬ P 57 := fun opp => cl88 opp
  have u12 : ¬ P 56 := fun opp => cl87 opp
  have u13 : ¬ P 55 := fun opp => cl86 opp
  have u14 : ¬ P 54 := fun opp => cl85 opp
  have u15 : ¬ P 52 := fun opp => cl125 opp
  have u16 : ¬ P 50 := fun opp => cl84 opp
  have u17 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u18 : ¬ P 274 := fun opp => cl177 opp
  have u19 : ¬ P 273 := fun opp => cl176 opp
  have u20 : ¬ P 270 := fun opp => cl158 opp
  have u21 : ¬ P 269 := fun opp => cl157 opp
  have u22 : ¬ P 266 := fun opp => cl156 opp
  have u23 : ¬ P 265 := fun opp => cl155 opp
  have u24 : ¬ P 262 := fun opp => cl138 opp
  have u25 : ¬ P 261 := fun opp => cl137 opp
  have u26 : ¬ P 260 := fun opp => cl136 opp
  have u27 : ¬ P 259 := fun opp => cl135 opp
  have u28 : ¬ P 258 := fun opp => cl134 opp
  have u29 : ¬ P 257 := fun opp => cl133 opp
  have u30 : ¬ P 256 := fun opp => cl132 opp
  have u31 : ¬ P 255 := fun opp => cl131 opp
  have u32 : ¬ P 59 := fun opp => cl463 u0 opp arg2
  have u33 : ¬ P 163 := fun opp => cl293 arg0 opp
  have u34 : ¬ P 167 := fun opp => cl297 arg0 opp
  have u35 : ¬ P 159 := fun opp => cl468 arg0 opp arg2
  have u36 : ¬ P 268 := fun opp => cl485 u0 arg0 opp
  have u37 : ¬ P 272 := fun opp => cl478 u0 arg0 opp
  have u38 : ¬ P 58 := fun opp => cl701 opp u35 u34 u33
  have u39 : ¬ P 62 := fun opp => cl703 opp u35 u34 u33
  have u40 : P 66 := Classical.byContradiction fun opp => cl8 u16 u9 u15 u10 u14 u13 u12 u11 u38 u32 u8 u7 u39 u6 u5 u4 opp u3 u2 u1
  have u41 : ¬ P 271 := fun opp => cl299 u40 opp
  have u42 : ¬ P 263 := fun opp => cl465 u17 u40 opp
  have u43 : ¬ P 267 := fun opp => cl466 u17 u40 opp
  exact cl19 u31 u30 u29 u28 u27 u26 u25 u24 u42 arg1 u23 u22 u43 u36 u21 u20 u41 u37 u19 u18

private theorem rup705 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl299 : Clause299 P)
    (cl465 : Clause465 P)
    (cl466 : Clause466 P)
    (cl19 : Clause19 P) : Clause705 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u1 : ¬ P 274 := fun opp => cl177 opp
  have u2 : ¬ P 273 := fun opp => cl176 opp
  have u3 : ¬ P 270 := fun opp => cl158 opp
  have u4 : ¬ P 269 := fun opp => cl157 opp
  have u5 : ¬ P 266 := fun opp => cl156 opp
  have u6 : ¬ P 265 := fun opp => cl155 opp
  have u7 : ¬ P 262 := fun opp => cl138 opp
  have u8 : ¬ P 261 := fun opp => cl137 opp
  have u9 : ¬ P 260 := fun opp => cl136 opp
  have u10 : ¬ P 259 := fun opp => cl135 opp
  have u11 : ¬ P 258 := fun opp => cl134 opp
  have u12 : ¬ P 257 := fun opp => cl133 opp
  have u13 : ¬ P 256 := fun opp => cl132 opp
  have u14 : ¬ P 255 := fun opp => cl131 opp
  have u15 : ¬ P 271 := fun opp => cl299 arg0 opp
  have u16 : ¬ P 263 := fun opp => cl465 u0 arg0 opp
  have u17 : ¬ P 267 := fun opp => cl466 u0 arg0 opp
  exact cl19 u14 u13 u12 u11 u10 u9 u8 u7 u16 arg3 u6 u5 u17 arg1 u4 u3 u15 arg2 u2 u1

private theorem rup706 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl460 : Clause460 P)
    (cl493 : Clause493 P)
    (cl208 : Clause208 P)
    (cl210 : Clause210 P)
    (cl212 : Clause212 P)
    (cl10 : Clause10 P) : Clause706 P := by
  intro arg0 arg1 arg2
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 109 := fun opp => cl57 opp
  have u2 : ¬ P 108 := fun opp => cl56 opp
  have u3 : ¬ P 105 := fun opp => cl55 opp
  have u4 : ¬ P 104 := fun opp => cl54 opp
  have u5 : ¬ P 101 := fun opp => cl53 opp
  have u6 : ¬ P 100 := fun opp => cl52 opp
  have u7 : ¬ P 97 := fun opp => cl51 opp
  have u8 : ¬ P 96 := fun opp => cl50 opp
  have u9 : ¬ P 95 := fun opp => cl49 opp
  have u10 : ¬ P 94 := fun opp => cl48 opp
  have u11 : ¬ P 93 := fun opp => cl47 opp
  have u12 : ¬ P 92 := fun opp => cl46 opp
  have u13 : ¬ P 91 := fun opp => cl45 opp
  have u14 : ¬ P 90 := fun opp => cl44 opp
  have u15 : ¬ P 99 := fun opp => cl460 u0 opp arg2
  have u16 : ¬ P 103 := fun opp => cl493 u0 opp arg2
  have u17 : ¬ P 98 := fun opp => cl208 arg0 opp
  have u18 : ¬ P 102 := fun opp => cl210 arg0 opp
  have u19 : ¬ P 106 := fun opp => cl212 arg0 opp
  exact cl10 u14 u13 u12 u11 u10 u9 u8 u7 u17 u15 u6 u5 u18 u16 u4 u3 u19 arg1 u2 u1

private theorem rup707 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl461 : Clause461 P)
    (cl278 : Clause278 P)
    (cl462 : Clause462 P)
    (cl700 : Clause700 P)
    (cl20 : Clause20 P)
    (cl460 : Clause460 P)
    (cl493 : Clause493 P)
    (cl463 : Clause463 P)
    (cl356 : Clause356 P)
    (cl270 : Clause270 P)
    (cl704 : Clause704 P)
    (cl11 : Clause11 P)
    (cl290 : Clause290 P)
    (cl349 : Clause349 P)
    (cl363 : Clause363 P)
    (cl705 : Clause705 P)
    (cl706 : Clause706 P)
    (cl8 : Clause8 P)
    (cl215 : Clause215 P)
    (cl216 : Clause216 P)
    (cl320 : Clause320 P)
    (cl10 : Clause10 P) : Clause707 P := by
  intro arg0 arg1 arg2
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 129 := fun opp => cl41 opp
  have u2 : ¬ P 128 := fun opp => cl40 opp
  have u3 : ¬ P 125 := fun opp => cl107 opp
  have u4 : ¬ P 124 := fun opp => cl106 opp
  have u5 : ¬ P 127 := fun opp => cl698 opp
  have u6 : ¬ P 121 := fun opp => cl39 opp
  have u7 : ¬ P 120 := fun opp => cl38 opp
  have u8 : ¬ P 117 := fun opp => cl37 opp
  have u9 : ¬ P 116 := fun opp => cl36 opp
  have u10 : ¬ P 115 := fun opp => cl35 opp
  have u11 : ¬ P 114 := fun opp => cl34 opp
  have u12 : ¬ P 113 := fun opp => cl33 opp
  have u13 : ¬ P 112 := fun opp => cl32 opp
  have u14 : ¬ P 111 := fun opp => cl31 opp
  have u15 : ¬ P 110 := fun opp => cl30 opp
  have u16 : ¬ P 69 := fun opp => cl97 opp
  have u17 : ¬ P 68 := fun opp => cl96 opp
  have u18 : ¬ P 67 := fun opp => cl672 opp
  have u19 : ¬ P 65 := fun opp => cl90 opp
  have u20 : ¬ P 64 := fun opp => cl89 opp
  have u21 : ¬ P 63 := fun opp => cl697 opp
  have u22 : ¬ P 61 := fun opp => cl166 opp
  have u23 : ¬ P 60 := fun opp => cl165 opp
  have u24 : ¬ P 51 := fun opp => cl163 opp
  have u25 : ¬ P 53 := fun opp => cl126 opp
  have u26 : ¬ P 57 := fun opp => cl88 opp
  have u27 : ¬ P 56 := fun opp => cl87 opp
  have u28 : ¬ P 55 := fun opp => cl86 opp
  have u29 : ¬ P 54 := fun opp => cl85 opp
  have u30 : ¬ P 52 := fun opp => cl125 opp
  have u31 : ¬ P 50 := fun opp => cl84 opp
  have u32 : ¬ P 109 := fun opp => cl57 opp
  have u33 : ¬ P 108 := fun opp => cl56 opp
  have u34 : ¬ P 105 := fun opp => cl55 opp
  have u35 : ¬ P 104 := fun opp => cl54 opp
  have u36 : ¬ P 101 := fun opp => cl53 opp
  have u37 : ¬ P 100 := fun opp => cl52 opp
  have u38 : ¬ P 97 := fun opp => cl51 opp
  have u39 : ¬ P 96 := fun opp => cl50 opp
  have u40 : ¬ P 95 := fun opp => cl49 opp
  have u41 : ¬ P 94 := fun opp => cl48 opp
  have u42 : ¬ P 93 := fun opp => cl47 opp
  have u43 : ¬ P 92 := fun opp => cl46 opp
  have u44 : ¬ P 91 := fun opp => cl45 opp
  have u45 : ¬ P 90 := fun opp => cl44 opp
  have u46 : ¬ P 277 := fun opp => cl461 u0 arg1 opp
  have u47 : ¬ P 276 := fun opp => cl278 arg1 opp
  have u48 : ¬ P 278 := fun opp => cl462 u0 arg1 opp
  have u49 : ¬ P 279 := fun opp => cl700 opp arg1 arg2
  have u50 : P 275 := Classical.byContradiction fun opp => cl20 opp u47 u46 u48 u49
  have u51 : ¬ P 99 := fun opp => cl460 u0 opp u50
  have u52 : ¬ P 103 := fun opp => cl493 u0 opp u50
  have u53 : ¬ P 59 := fun opp => cl463 u0 opp u50
  have u54 : ¬ P 126 := fun opp => cl356 opp arg1
  have u55 : ¬ P 122 := fun opp => cl270 opp arg1
  have u56 : ¬ P 123 := fun opp => cl704 opp arg0 u50
  have u57 : P 119 := Classical.byContradiction fun opp => cl11 u15 u14 u13 u12 u11 u10 u9 u8 arg2 opp u7 u6 u55 u56 u4 u3 u54 u5 u2 u1
  have u58 : ¬ P 107 := fun opp => cl290 opp u57
  have u59 : ¬ P 272 := fun opp => cl349 u57 opp
  have u60 : ¬ P 268 := fun opp => cl363 u57 opp
  have u61 : ¬ P 66 := fun opp => cl705 opp u60 u59 arg0
  have u62 : ¬ P 58 := fun opp => cl706 opp u58 u50
  have u63 : P 62 := Classical.byContradiction fun opp => cl8 u31 u24 u30 u25 u29 u28 u27 u26 u62 u53 u23 u22 opp u21 u20 u19 u61 u18 u17 u16
  have u64 : ¬ P 98 := fun opp => cl215 u63 opp
  have u65 : ¬ P 102 := fun opp => cl216 u63 opp
  have u66 : ¬ P 106 := fun opp => cl320 u63 opp
  exact cl10 u45 u44 u43 u42 u41 u40 u39 u38 u64 u51 u37 u36 u65 u52 u35 u34 u66 u58 u33 u32

private theorem rup708 (P : Nat → Prop)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl215 : Clause215 P)
    (cl216 : Clause216 P)
    (cl320 : Clause320 P)
    (cl10 : Clause10 P) : Clause708 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 109 := fun opp => cl57 opp
  have u1 : ¬ P 108 := fun opp => cl56 opp
  have u2 : ¬ P 105 := fun opp => cl55 opp
  have u3 : ¬ P 104 := fun opp => cl54 opp
  have u4 : ¬ P 101 := fun opp => cl53 opp
  have u5 : ¬ P 100 := fun opp => cl52 opp
  have u6 : ¬ P 97 := fun opp => cl51 opp
  have u7 : ¬ P 96 := fun opp => cl50 opp
  have u8 : ¬ P 95 := fun opp => cl49 opp
  have u9 : ¬ P 94 := fun opp => cl48 opp
  have u10 : ¬ P 93 := fun opp => cl47 opp
  have u11 : ¬ P 92 := fun opp => cl46 opp
  have u12 : ¬ P 91 := fun opp => cl45 opp
  have u13 : ¬ P 90 := fun opp => cl44 opp
  have u14 : ¬ P 98 := fun opp => cl215 arg0 opp
  have u15 : ¬ P 102 := fun opp => cl216 arg0 opp
  have u16 : ¬ P 106 := fun opp => cl320 arg0 opp
  exact cl10 u13 u12 u11 u10 u9 u8 u7 u6 u14 arg2 u5 u4 u15 arg3 u3 u2 u16 arg1 u1 u0

private theorem rup709 (P : Nat → Prop)
    (cl582 : Clause582 P)
    (cl689 : Clause689 P)
    (cl368 : Clause368 P)
    (cl369 : Clause369 P)
    (cl4 : Clause4 P) : Clause709 P := by
  intro arg0 arg1
  have u0 : ¬ P 19 := fun opp => cl582 opp
  have u1 : ¬ P 18 := fun opp => cl689 opp
  have u2 : ¬ P 16 := fun opp => cl368 arg0 opp
  have u3 : ¬ P 17 := fun opp => cl369 arg0 opp
  exact cl4 arg1 u2 u3 u1 u0

private theorem rup710 (P : Nat → Prop)
    (cl91 : Clause91 P)
    (cl92 : Clause92 P)
    (cl93 : Clause93 P)
    (cl94 : Clause94 P)
    (cl95 : Clause95 P)
    (cl129 : Clause129 P)
    (cl130 : Clause130 P)
    (cl169 : Clause169 P)
    (cl159 : Clause159 P)
    (cl160 : Clause160 P)
    (cl161 : Clause161 P)
    (cl162 : Clause162 P)
    (cl688 : Clause688 P)
    (cl584 : Clause584 P)
    (cl680 : Clause680 P)
    (cl616 : Clause616 P)
    (cl709 : Clause709 P)
    (cl2 : Clause2 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl18 : Clause18 P) : Clause710 P := by
  intro arg0 arg1 arg2 arg3 arg4 arg5
  have u0 : ¬ P 235 := fun opp => cl91 opp
  have u1 : ¬ P 236 := fun opp => cl92 opp
  have u2 : ¬ P 237 := fun opp => cl93 opp
  have u3 : ¬ P 238 := fun opp => cl94 opp
  have u4 : ¬ P 240 := fun opp => cl95 opp
  have u5 : ¬ P 241 := fun opp => cl129 opp
  have u6 : ¬ P 242 := fun opp => cl130 opp
  have u7 : ¬ P 239 := fun opp => cl169 opp
  have u8 : ¬ P 245 := fun opp => cl159 opp
  have u9 : ¬ P 246 := fun opp => cl160 opp
  have u10 : ¬ P 249 := fun opp => cl161 opp
  have u11 : ¬ P 250 := fun opp => cl162 opp
  have u12 : ¬ P 8 := fun opp => cl688 opp
  have u13 : ¬ P 9 := fun opp => cl584 opp
  have u14 : ¬ P 6 := fun opp => cl680 opp
  have u15 : ¬ P 15 := fun opp => cl616 opp arg2 arg3 arg0 arg4 arg5 arg1
  have u16 : ¬ P 7 := fun opp => cl709 opp u15
  have u17 : P 5 := Classical.byContradiction fun opp => cl2 opp u14 u16 u12 u13
  have u18 : ¬ P 253 := fun opp => cl401 u17 opp
  have u19 : ¬ P 254 := fun opp => cl402 u17 opp
  exact cl18 u0 u1 u2 u3 u7 u4 u5 u6 arg3 arg4 u8 u9 arg2 arg5 u10 u11 arg0 arg1 u18 u19

private theorem rup711 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl681 : Clause681 P)
    (cl270 : Clause270 P)
    (cl278 : Clause278 P)
    (cl356 : Clause356 P)
    (cl462 : Clause462 P)
    (cl461 : Clause461 P)
    (cl700 : Clause700 P)
    (cl20 : Clause20 P)
    (cl463 : Clause463 P)
    (cl493 : Clause493 P)
    (cl460 : Clause460 P)
    (cl707 : Clause707 P)
    (cl272 : Clause272 P)
    (cl275 : Clause275 P)
    (cl564 : Clause564 P)
    (cl217 : Clause217 P)
    (cl449 : Clause449 P)
    (cl11 : Clause11 P)
    (cl290 : Clause290 P)
    (cl355 : Clause355 P)
    (cl706 : Clause706 P)
    (cl708 : Clause708 P)
    (cl8 : Clause8 P)
    (cl218 : Clause218 P)
    (cl443 : Clause443 P)
    (cl444 : Clause444 P)
    (cl710 : Clause710 P) : Clause711 P := by
  intro arg0 arg1
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 129 := fun opp => cl41 opp
  have u2 : ¬ P 128 := fun opp => cl40 opp
  have u3 : ¬ P 125 := fun opp => cl107 opp
  have u4 : ¬ P 124 := fun opp => cl106 opp
  have u5 : ¬ P 127 := fun opp => cl698 opp
  have u6 : ¬ P 121 := fun opp => cl39 opp
  have u7 : ¬ P 120 := fun opp => cl38 opp
  have u8 : ¬ P 117 := fun opp => cl37 opp
  have u9 : ¬ P 116 := fun opp => cl36 opp
  have u10 : ¬ P 115 := fun opp => cl35 opp
  have u11 : ¬ P 114 := fun opp => cl34 opp
  have u12 : ¬ P 113 := fun opp => cl33 opp
  have u13 : ¬ P 112 := fun opp => cl32 opp
  have u14 : ¬ P 111 := fun opp => cl31 opp
  have u15 : ¬ P 110 := fun opp => cl30 opp
  have u16 : ¬ P 69 := fun opp => cl97 opp
  have u17 : ¬ P 68 := fun opp => cl96 opp
  have u18 : ¬ P 67 := fun opp => cl672 opp
  have u19 : ¬ P 65 := fun opp => cl90 opp
  have u20 : ¬ P 64 := fun opp => cl89 opp
  have u21 : ¬ P 63 := fun opp => cl697 opp
  have u22 : ¬ P 61 := fun opp => cl166 opp
  have u23 : ¬ P 60 := fun opp => cl165 opp
  have u24 : ¬ P 51 := fun opp => cl163 opp
  have u25 : ¬ P 53 := fun opp => cl126 opp
  have u26 : ¬ P 57 := fun opp => cl88 opp
  have u27 : ¬ P 56 := fun opp => cl87 opp
  have u28 : ¬ P 55 := fun opp => cl86 opp
  have u29 : ¬ P 54 := fun opp => cl85 opp
  have u30 : ¬ P 52 := fun opp => cl125 opp
  have u31 : ¬ P 50 := fun opp => cl84 opp
  have u32 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u33 : ¬ P 122 := fun opp => cl270 opp arg0
  have u34 : ¬ P 276 := fun opp => cl278 arg0 opp
  have u35 : ¬ P 126 := fun opp => cl356 opp arg0
  have u36 : ¬ P 278 := fun opp => cl462 u0 arg0 opp
  have u37 : ¬ P 277 := fun opp => cl461 u0 arg0 opp
  have u38 : ¬ P 279 := fun opp => cl700 opp arg0 arg1
  have u39 : P 275 := Classical.byContradiction fun opp => cl20 opp u34 u37 u36 u38
  have u40 : ¬ P 59 := fun opp => cl463 u0 opp u39
  have u41 : ¬ P 103 := fun opp => cl493 u0 opp u39
  have u42 : ¬ P 99 := fun opp => cl460 u0 opp u39
  have u43 : P 264 := Classical.byContradiction fun opp => cl707 opp arg0 arg1
  have u44 : ¬ P 244 := fun opp => cl272 opp u43
  have u45 : ¬ P 282 := fun opp => cl275 u43 opp
  have u46 : P 283 := Classical.byContradiction fun opp => cl564 u39 u45 opp
  have u47 : ¬ P 248 := fun opp => cl217 opp u46
  have u48 : ¬ P 123 := fun opp => cl449 opp arg0 u46
  have u49 : P 119 := Classical.byContradiction fun opp => cl11 u15 u14 u13 u12 u11 u10 u9 u8 arg1 opp u7 u6 u33 u48 u4 u3 u35 u5 u2 u1
  have u50 : ¬ P 107 := fun opp => cl290 opp u49
  have u51 : ¬ P 252 := fun opp => cl355 u49 opp
  have u52 : ¬ P 58 := fun opp => cl706 opp u50 u39
  have u53 : ¬ P 62 := fun opp => cl708 opp u50 u42 u41
  have u54 : P 66 := Classical.byContradiction fun opp => cl8 u31 u24 u30 u25 u29 u28 u27 u26 u52 u40 u23 u22 u53 u21 u20 u19 opp u18 u17 u16
  have u55 : ¬ P 251 := fun opp => cl218 u54 opp
  have u56 : ¬ P 243 := fun opp => cl443 u32 u54 opp
  have u57 : ¬ P 247 := fun opp => cl444 u32 u54 opp
  exact cl710 u55 u51 u57 u56 u44 u47

private theorem rup712 (P : Nat → Prop)
    (cl349 : Clause349 P)
    (cl363 : Clause363 P)
    (cl705 : Clause705 P) : Clause712 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 272 := fun opp => cl349 arg0 opp
  have u1 : ¬ P 268 := fun opp => cl363 arg0 opp
  exact cl705 arg1 u1 u0 arg2

private theorem rup713 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl695 : Clause695 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl485 : Clause485 P)
    (cl318 : Clause318 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl622 : Clause622 P)
    (cl564 : Clause564 P)
    (cl11 : Clause11 P)
    (cl351 : Clause351 P) : Clause713 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u2 : ¬ P 129 := fun opp => cl41 opp
  have u3 : ¬ P 128 := fun opp => cl40 opp
  have u4 : ¬ P 125 := fun opp => cl107 opp
  have u5 : ¬ P 124 := fun opp => cl106 opp
  have u6 : ¬ P 127 := fun opp => cl698 opp
  have u7 : ¬ P 121 := fun opp => cl39 opp
  have u8 : ¬ P 120 := fun opp => cl38 opp
  have u9 : ¬ P 117 := fun opp => cl37 opp
  have u10 : ¬ P 116 := fun opp => cl36 opp
  have u11 : ¬ P 115 := fun opp => cl35 opp
  have u12 : ¬ P 114 := fun opp => cl34 opp
  have u13 : ¬ P 113 := fun opp => cl33 opp
  have u14 : ¬ P 112 := fun opp => cl32 opp
  have u15 : ¬ P 111 := fun opp => cl31 opp
  have u16 : ¬ P 110 := fun opp => cl30 opp
  have u17 : ¬ P 123 := fun opp => cl485 u1 opp arg1
  have u18 : ¬ P 283 := fun opp => cl318 arg1 opp
  have u19 : ¬ P 118 := fun opp => cl648 opp arg3 u0
  have u20 : ¬ P 191 := fun opp => cl711 opp u19
  have u21 : ¬ P 126 := fun opp => cl622 opp u20 arg3 arg0
  have u22 : P 282 := Classical.byContradiction fun opp => cl564 arg0 opp u18
  have u23 : P 122 := Classical.byContradiction fun opp => cl11 u16 u15 u14 u13 u12 u11 u10 u9 u19 arg2 u8 u7 opp u17 u5 u4 u21 u6 u3 u2
  exact cl351 u23 u22

private theorem rup714 (P : Nat → Prop)
    (cl199 : Clause199 P)
    (cl407 : Clause407 P)
    (cl20 : Clause20 P) : Clause714 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 277 := fun opp => cl199 opp arg0
  have u1 : ¬ P 278 := fun opp => cl407 opp arg0
  exact cl20 arg1 arg3 u0 u1 arg2

private theorem rup715 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl190 : Clause190 P)
    (cl357 : Clause357 P)
    (cl11 : Clause11 P) : Clause715 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 127 := fun opp => cl698 opp
  have u5 : ¬ P 121 := fun opp => cl39 opp
  have u6 : ¬ P 120 := fun opp => cl38 opp
  have u7 : ¬ P 117 := fun opp => cl37 opp
  have u8 : ¬ P 116 := fun opp => cl36 opp
  have u9 : ¬ P 115 := fun opp => cl35 opp
  have u10 : ¬ P 114 := fun opp => cl34 opp
  have u11 : ¬ P 113 := fun opp => cl33 opp
  have u12 : ¬ P 112 := fun opp => cl32 opp
  have u13 : ¬ P 111 := fun opp => cl31 opp
  have u14 : ¬ P 110 := fun opp => cl30 opp
  have u15 : ¬ P 122 := fun opp => cl190 opp arg0
  have u16 : ¬ P 126 := fun opp => cl357 opp arg0
  exact cl11 u14 u13 u12 u11 u10 u9 u8 u7 arg3 arg2 u6 u5 u15 arg1 u3 u2 u16 u4 u1 u0

private theorem rup716 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl675 : Clause675 P)
    (cl561 : Clause561 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl318 : Clause318 P)
    (cl485 : Clause485 P)
    (cl713 : Clause713 P)
    (cl714 : Clause714 P)
    (cl715 : Clause715 P)
    (cl15 : Clause15 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl21 : Clause21 P) : Clause716 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 193 := fun opp => cl675 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 118 := fun opp => cl648 opp arg3 u1
  have u4 : ¬ P 191 := fun opp => cl711 opp u3
  have u5 : ¬ P 276 := fun opp => cl593 opp u1 u4 arg3
  have u6 : ¬ P 283 := fun opp => cl318 arg0 opp
  have u7 : ¬ P 123 := fun opp => cl485 u0 opp arg0
  have u8 : ¬ P 275 := fun opp => cl713 opp arg0 arg1 arg3
  have u9 : ¬ P 282 := fun opp => cl714 opp u8 arg2 u5
  have u10 : ¬ P 192 := fun opp => cl715 opp u7 arg1 u3
  have u11 : P 190 := Classical.byContradiction fun opp => cl15 opp u4 u10 u1 arg3
  have u12 : ¬ P 280 := fun opp => cl198 u11 opp
  have u13 : ¬ P 281 := fun opp => cl247 u11 opp
  exact cl21 u12 u13 u9 u6 u2

private theorem rup717 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl675 : Clause675 P)
    (cl561 : Clause561 P)
    (cl698 : Clause698 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl252 : Clause252 P)
    (cl712 : Clause712 P)
    (cl716 : Clause716 P)
    (cl705 : Clause705 P)
    (cl478 : Clause478 P)
    (cl715 : Clause715 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl588 : Clause588 P)
    (cl714 : Clause714 P)
    (cl21 : Clause21 P)
    (cl20 : Clause20 P)
    (cl232 : Clause232 P)
    (cl647 : Clause647 P) : Clause717 P := by
  intro arg0 arg1 arg2
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 193 := fun opp => cl675 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 127 := fun opp => cl698 opp
  have u4 : ¬ P 118 := fun opp => cl648 opp arg2 u1
  have u5 : ¬ P 191 := fun opp => cl711 opp u4
  have u6 : ¬ P 276 := fun opp => cl593 opp u1 u5 arg2
  have u7 : ¬ P 279 := fun opp => cl252 arg0 opp
  have u8 : ¬ P 119 := fun opp => cl712 opp arg0 arg1
  have u9 : ¬ P 268 := fun opp => cl716 opp u8 u7 arg2
  have u10 : P 272 := Classical.byContradiction fun opp => cl705 arg0 u9 opp arg1
  have u11 : ¬ P 123 := fun opp => cl478 u0 opp u10
  have u12 : ¬ P 192 := fun opp => cl715 opp u11 u8 u4
  have u13 : P 190 := Classical.byContradiction fun opp => cl15 opp u5 u12 u1 arg2
  have u14 : ¬ P 275 := fun opp => cl196 u13 opp
  have u15 : ¬ P 280 := fun opp => cl198 u13 opp
  have u16 : ¬ P 281 := fun opp => cl247 u13 opp
  have u17 : ¬ P 278 := fun opp => cl588 opp u13
  have u18 : ¬ P 282 := fun opp => cl714 opp u14 u7 u6
  have u19 : P 283 := Classical.byContradiction fun opp => cl21 u15 u16 u18 opp u2
  have u20 : P 277 := Classical.byContradiction fun opp => cl20 u14 u6 opp u17 u7
  have u21 : ¬ P 126 := fun opp => cl232 opp u19
  exact cl647 u20 u21 u3 u11 u8

private theorem rup718 (P : Nat → Prop)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl232 : Clause232 P)
    (cl352 : Clause352 P)
    (cl11 : Clause11 P) : Clause718 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 129 := fun opp => cl41 opp
  have u1 : ¬ P 128 := fun opp => cl40 opp
  have u2 : ¬ P 125 := fun opp => cl107 opp
  have u3 : ¬ P 124 := fun opp => cl106 opp
  have u4 : ¬ P 127 := fun opp => cl698 opp
  have u5 : ¬ P 121 := fun opp => cl39 opp
  have u6 : ¬ P 120 := fun opp => cl38 opp
  have u7 : ¬ P 117 := fun opp => cl37 opp
  have u8 : ¬ P 116 := fun opp => cl36 opp
  have u9 : ¬ P 115 := fun opp => cl35 opp
  have u10 : ¬ P 114 := fun opp => cl34 opp
  have u11 : ¬ P 113 := fun opp => cl33 opp
  have u12 : ¬ P 112 := fun opp => cl32 opp
  have u13 : ¬ P 111 := fun opp => cl31 opp
  have u14 : ¬ P 110 := fun opp => cl30 opp
  have u15 : ¬ P 126 := fun opp => cl232 opp arg0
  have u16 : ¬ P 122 := fun opp => cl352 opp arg0
  exact cl11 u14 u13 u12 u11 u10 u9 u8 u7 arg3 arg2 u6 u5 u16 arg1 u3 u2 u15 u4 u1 u0

private theorem rup719 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl561 : Clause561 P)
    (cl41 : Clause41 P)
    (cl40 : Clause40 P)
    (cl107 : Clause107 P)
    (cl106 : Clause106 P)
    (cl698 : Clause698 P)
    (cl39 : Clause39 P)
    (cl38 : Clause38 P)
    (cl37 : Clause37 P)
    (cl36 : Clause36 P)
    (cl35 : Clause35 P)
    (cl34 : Clause34 P)
    (cl33 : Clause33 P)
    (cl32 : Clause32 P)
    (cl31 : Clause31 P)
    (cl30 : Clause30 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl715 : Clause715 P)
    (cl15 : Clause15 P)
    (cl196 : Clause196 P)
    (cl198 : Clause198 P)
    (cl247 : Clause247 P)
    (cl718 : Clause718 P)
    (cl21 : Clause21 P)
    (cl351 : Clause351 P)
    (cl714 : Clause714 P)
    (cl11 : Clause11 P)
    (cl417 : Clause417 P) : Clause719 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 284 := fun opp => cl561 opp
  have u2 : ¬ P 129 := fun opp => cl41 opp
  have u3 : ¬ P 128 := fun opp => cl40 opp
  have u4 : ¬ P 125 := fun opp => cl107 opp
  have u5 : ¬ P 124 := fun opp => cl106 opp
  have u6 : ¬ P 127 := fun opp => cl698 opp
  have u7 : ¬ P 121 := fun opp => cl39 opp
  have u8 : ¬ P 120 := fun opp => cl38 opp
  have u9 : ¬ P 117 := fun opp => cl37 opp
  have u10 : ¬ P 116 := fun opp => cl36 opp
  have u11 : ¬ P 115 := fun opp => cl35 opp
  have u12 : ¬ P 114 := fun opp => cl34 opp
  have u13 : ¬ P 113 := fun opp => cl33 opp
  have u14 : ¬ P 112 := fun opp => cl32 opp
  have u15 : ¬ P 111 := fun opp => cl31 opp
  have u16 : ¬ P 110 := fun opp => cl30 opp
  have u17 : ¬ P 118 := fun opp => cl648 opp arg2 u0
  have u18 : ¬ P 191 := fun opp => cl711 opp u17
  have u19 : ¬ P 276 := fun opp => cl593 opp u0 u18 arg2
  have u20 : ¬ P 192 := fun opp => cl715 opp arg0 arg1 u17
  have u21 : P 190 := Classical.byContradiction fun opp => cl15 opp u18 u20 u0 arg2
  have u22 : ¬ P 275 := fun opp => cl196 u21 opp
  have u23 : ¬ P 280 := fun opp => cl198 u21 opp
  have u24 : ¬ P 281 := fun opp => cl247 u21 opp
  have u25 : ¬ P 283 := fun opp => cl718 opp arg0 arg1 u17
  have u26 : P 282 := Classical.byContradiction fun opp => cl21 u23 u24 opp u25 u1
  have u27 : ¬ P 122 := fun opp => cl351 opp u26
  have u28 : P 279 := Classical.byContradiction fun opp => cl714 u26 u22 opp u19
  have u29 : P 126 := Classical.byContradiction fun opp => cl11 u16 u15 u14 u13 u12 u11 u10 u9 u17 arg1 u8 u7 u27 arg0 u5 u4 opp u6 u3 u2
  exact cl417 u29 u28

private theorem rup720 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl175 : Clause175 P)
    (cl174 : Clause174 P)
    (cl173 : Clause173 P)
    (cl154 : Clause154 P)
    (cl153 : Clause153 P)
    (cl152 : Clause152 P)
    (cl164 : Clause164 P)
    (cl128 : Clause128 P)
    (cl127 : Clause127 P)
    (cl122 : Clause122 P)
    (cl121 : Clause121 P)
    (cl120 : Clause120 P)
    (cl119 : Clause119 P)
    (cl118 : Clause118 P)
    (cl277 : Clause277 P)
    (cl203 : Clause203 P)
    (cl249 : Clause249 P)
    (cl251 : Clause251 P)
    (cl262 : Clause262 P)
    (cl263 : Clause263 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl266 : Clause266 P)
    (cl267 : Clause267 P)
    (cl8 : Clause8 P)
    (cl446 : Clause446 P)
    (cl467 : Clause467 P)
    (cl699 : Clause699 P)
    (cl17 : Clause17 P)
    (cl242 : Clause242 P) : Clause720 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 67 := fun opp => cl672 opp
  have u3 : ¬ P 65 := fun opp => cl90 opp
  have u4 : ¬ P 64 := fun opp => cl89 opp
  have u5 : ¬ P 63 := fun opp => cl697 opp
  have u6 : ¬ P 61 := fun opp => cl166 opp
  have u7 : ¬ P 60 := fun opp => cl165 opp
  have u8 : ¬ P 51 := fun opp => cl163 opp
  have u9 : ¬ P 53 := fun opp => cl126 opp
  have u10 : ¬ P 57 := fun opp => cl88 opp
  have u11 : ¬ P 56 := fun opp => cl87 opp
  have u12 : ¬ P 55 := fun opp => cl86 opp
  have u13 : ¬ P 54 := fun opp => cl85 opp
  have u14 : ¬ P 52 := fun opp => cl125 opp
  have u15 : ¬ P 50 := fun opp => cl84 opp
  have u16 : ¬ P 234 := fun opp => cl175 opp
  have u17 : ¬ P 233 := fun opp => cl174 opp
  have u18 : ¬ P 230 := fun opp => cl173 opp
  have u19 : ¬ P 229 := fun opp => cl154 opp
  have u20 : ¬ P 226 := fun opp => cl153 opp
  have u21 : ¬ P 225 := fun opp => cl152 opp
  have u22 : ¬ P 220 := fun opp => cl164 opp
  have u23 : ¬ P 222 := fun opp => cl128 opp
  have u24 : ¬ P 221 := fun opp => cl127 opp
  have u25 : ¬ P 219 := fun opp => cl122 opp
  have u26 : ¬ P 218 := fun opp => cl121 opp
  have u27 : ¬ P 217 := fun opp => cl120 opp
  have u28 : ¬ P 216 := fun opp => cl119 opp
  have u29 : ¬ P 215 := fun opp => cl118 opp
  have u30 : ¬ P 228 := fun opp => cl277 arg1 opp
  have u31 : ¬ P 208 := fun opp => cl203 arg1 opp
  have u32 : ¬ P 58 := fun opp => cl249 opp arg0
  have u33 : ¬ P 62 := fun opp => cl251 opp arg0
  have u34 : ¬ P 203 := fun opp => cl262 opp arg0
  have u35 : ¬ P 223 := fun opp => cl263 opp arg0
  have u36 : ¬ P 227 := fun opp => cl264 opp arg0
  have u37 : ¬ P 231 := fun opp => cl265 opp arg0
  have u38 : ¬ P 207 := fun opp => cl266 opp arg0
  have u39 : ¬ P 211 := fun opp => cl267 opp arg0
  have u40 : P 59 := Classical.byContradiction fun opp => cl8 u15 u8 u14 u9 u13 u12 u11 u10 u32 opp u7 u6 u33 u5 u4 u3 arg2 u2 u1 u0
  have u41 : ¬ P 212 := fun opp => cl446 u40 arg1 opp
  have u42 : ¬ P 232 := fun opp => cl467 u40 arg1 opp
  have u43 : P 204 := Classical.byContradiction fun opp => cl699 opp u39 u31 u41 u34 u38
  have u44 : P 224 := Classical.byContradiction fun opp => cl17 u29 u28 u27 u26 u25 u22 u24 u23 u35 opp u21 u20 u36 u30 u19 u18 u37 u42 u17 u16
  exact cl242 u43 u44

private theorem rup721 (P : Nat → Prop)
    (cl688 : Clause688 P)
    (cl584 : Clause584 P)
    (cl680 : Clause680 P)
    (cl486 : Clause486 P)
    (cl487 : Clause487 P)
    (cl709 : Clause709 P)
    (cl2 : Clause2 P) : Clause721 P := by
  intro arg0 arg1
  have u0 : ¬ P 8 := fun opp => cl688 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 6 := fun opp => cl680 opp
  have u3 : ¬ P 15 := fun opp => cl486 opp arg0 arg1
  have u4 : ¬ P 5 := fun opp => cl487 opp arg0 arg1
  have u5 : ¬ P 7 := fun opp => cl709 opp u3
  exact cl2 u4 u2 u5 u0 u1

private theorem rup722 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl247 : Clause247 P)
    (cl15 : Clause15 P)
    (cl317 : Clause317 P)
    (cl20 : Clause20 P)
    (cl721 : Clause721 P) : Clause722 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 118 := fun opp => cl648 opp arg3 u0
  have u2 : ¬ P 191 := fun opp => cl711 opp u1
  have u3 : ¬ P 276 := fun opp => cl593 opp u0 u2 arg3
  have u4 : ¬ P 190 := fun opp => cl247 opp arg0
  have u5 : P 192 := Classical.byContradiction fun opp => cl15 u4 u2 opp u0 arg3
  have u6 : ¬ P 277 := fun opp => cl317 u5 opp
  have u7 : P 278 := Classical.byContradiction fun opp => cl20 arg2 u3 u6 opp arg1
  exact cl721 u7 arg0

private theorem rup723 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl695 : Clause695 P)
    (cl561 : Clause561 P)
    (cl722 : Clause722 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl714 : Clause714 P)
    (cl203 : Clause203 P)
    (cl476 : Clause476 P)
    (cl446 : Clause446 P)
    (cl21 : Clause21 P)
    (cl206 : Clause206 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl603 : Clause603 P)
    (cl699 : Clause699 P) : Clause723 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 281 := fun opp => cl722 opp arg1 arg2 arg4
  have u4 : ¬ P 118 := fun opp => cl648 opp arg4 u0
  have u5 : ¬ P 191 := fun opp => cl711 opp u4
  have u6 : ¬ P 276 := fun opp => cl593 opp u0 u5 arg4
  have u7 : ¬ P 282 := fun opp => cl714 opp arg2 arg1 u6
  have u8 : ¬ P 208 := fun opp => cl203 arg3 opp
  have u9 : ¬ P 280 := fun opp => cl476 u1 arg0 opp
  have u10 : ¬ P 212 := fun opp => cl446 arg0 arg3 opp
  have u11 : P 283 := Classical.byContradiction fun opp => cl21 u9 u3 u7 opp u2
  have u12 : ¬ P 211 := fun opp => cl206 opp u11
  have u13 : ¬ P 207 := fun opp => cl353 opp u11
  have u14 : ¬ P 203 := fun opp => cl418 opp u11
  have u15 : ¬ P 204 := fun opp => cl603 u11 arg2 opp arg1 arg4 arg3
  exact cl699 u15 u12 u8 u10 u14 u13

private theorem rup724 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl695 : Clause695 P)
    (cl561 : Clause561 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl722 : Clause722 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl714 : Clause714 P)
    (cl297 : Clause297 P)
    (cl293 : Clause293 P)
    (cl203 : Clause203 P)
    (cl208 : Clause208 P)
    (cl210 : Clause210 P)
    (cl212 : Clause212 P)
    (cl701 : Clause701 P)
    (cl477 : Clause477 P)
    (cl21 : Clause21 P)
    (cl206 : Clause206 P)
    (cl248 : Clause248 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl603 : Clause603 P)
    (cl20 : Clause20 P)
    (cl699 : Clause699 P)
    (cl209 : Clause209 P)
    (cl229 : Clause229 P)
    (cl447 : Clause447 P)
    (cl10 : Clause10 P) : Clause724 P := by
  intro arg0 arg1 arg2 arg3 arg4
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u2 : ¬ P 284 := fun opp => cl561 opp
  have u3 : ¬ P 109 := fun opp => cl57 opp
  have u4 : ¬ P 108 := fun opp => cl56 opp
  have u5 : ¬ P 105 := fun opp => cl55 opp
  have u6 : ¬ P 104 := fun opp => cl54 opp
  have u7 : ¬ P 101 := fun opp => cl53 opp
  have u8 : ¬ P 100 := fun opp => cl52 opp
  have u9 : ¬ P 97 := fun opp => cl51 opp
  have u10 : ¬ P 96 := fun opp => cl50 opp
  have u11 : ¬ P 95 := fun opp => cl49 opp
  have u12 : ¬ P 94 := fun opp => cl48 opp
  have u13 : ¬ P 93 := fun opp => cl47 opp
  have u14 : ¬ P 92 := fun opp => cl46 opp
  have u15 : ¬ P 91 := fun opp => cl45 opp
  have u16 : ¬ P 90 := fun opp => cl44 opp
  have u17 : ¬ P 281 := fun opp => cl722 opp arg1 arg2 arg4
  have u18 : ¬ P 118 := fun opp => cl648 opp arg4 u0
  have u19 : ¬ P 191 := fun opp => cl711 opp u18
  have u20 : ¬ P 276 := fun opp => cl593 opp u0 u19 arg4
  have u21 : ¬ P 282 := fun opp => cl714 opp arg2 arg1 u20
  have u22 : ¬ P 167 := fun opp => cl297 arg3 opp
  have u23 : ¬ P 163 := fun opp => cl293 arg3 opp
  have u24 : ¬ P 208 := fun opp => cl203 arg3 opp
  have u25 : ¬ P 98 := fun opp => cl208 arg0 opp
  have u26 : ¬ P 102 := fun opp => cl210 arg0 opp
  have u27 : ¬ P 106 := fun opp => cl212 arg0 opp
  have u28 : P 159 := Classical.byContradiction fun opp => cl701 arg0 opp u22 u23
  have u29 : ¬ P 280 := fun opp => cl477 u1 u28 opp
  have u30 : P 283 := Classical.byContradiction fun opp => cl21 u29 u17 u21 opp u2
  have u31 : ¬ P 211 := fun opp => cl206 opp u30
  have u32 : ¬ P 278 := fun opp => cl248 opp u30
  have u33 : ¬ P 207 := fun opp => cl353 opp u30
  have u34 : ¬ P 203 := fun opp => cl418 opp u30
  have u35 : ¬ P 204 := fun opp => cl603 u30 arg2 opp arg1 arg4 arg3
  have u36 : P 277 := Classical.byContradiction fun opp => cl20 arg2 u20 opp u32 arg1
  have u37 : P 212 := Classical.byContradiction fun opp => cl699 u35 u31 u24 opp u34 u33
  have u38 : ¬ P 99 := fun opp => cl209 opp u36
  have u39 : ¬ P 103 := fun opp => cl229 opp u36
  have u40 : ¬ P 107 := fun opp => cl447 opp arg3 u37
  exact cl10 u16 u15 u14 u13 u12 u11 u10 u9 u25 u38 u8 u7 u26 u39 u6 u5 u27 u40 u4 u3

private theorem rup725 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl695 : Clause695 P)
    (cl561 : Clause561 P)
    (cl717 : Clause717 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl203 : Clause203 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl704 : Clause704 P)
    (cl720 : Clause720 P)
    (cl714 : Clause714 P)
    (cl722 : Clause722 P)
    (cl723 : Clause723 P)
    (cl724 : Clause724 P)
    (cl8 : Clause8 P)
    (cl703 : Clause703 P)
    (cl477 : Clause477 P)
    (cl21 : Clause21 P)
    (cl206 : Clause206 P)
    (cl248 : Clause248 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl603 : Clause603 P)
    (cl20 : Clause20 P)
    (cl699 : Clause699 P)
    (cl209 : Clause209 P)
    (cl229 : Clause229 P)
    (cl447 : Clause447 P)
    (cl708 : Clause708 P) : Clause725 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 69 := fun opp => cl97 opp
  have u2 : ¬ P 68 := fun opp => cl96 opp
  have u3 : ¬ P 67 := fun opp => cl672 opp
  have u4 : ¬ P 65 := fun opp => cl90 opp
  have u5 : ¬ P 64 := fun opp => cl89 opp
  have u6 : ¬ P 63 := fun opp => cl697 opp
  have u7 : ¬ P 61 := fun opp => cl166 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 51 := fun opp => cl163 opp
  have u10 : ¬ P 53 := fun opp => cl126 opp
  have u11 : ¬ P 57 := fun opp => cl88 opp
  have u12 : ¬ P 56 := fun opp => cl87 opp
  have u13 : ¬ P 55 := fun opp => cl86 opp
  have u14 : ¬ P 54 := fun opp => cl85 opp
  have u15 : ¬ P 52 := fun opp => cl125 opp
  have u16 : ¬ P 50 := fun opp => cl84 opp
  have u17 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u18 : ¬ P 284 := fun opp => cl561 opp
  have u19 : ¬ P 66 := fun opp => cl717 opp arg1 arg2
  have u20 : ¬ P 118 := fun opp => cl648 opp arg2 u0
  have u21 : ¬ P 191 := fun opp => cl711 opp u20
  have u22 : ¬ P 276 := fun opp => cl593 opp u0 u21 arg2
  have u23 : ¬ P 208 := fun opp => cl203 arg0 opp
  have u24 : ¬ P 163 := fun opp => cl293 arg0 opp
  have u25 : ¬ P 167 := fun opp => cl297 arg0 opp
  have u26 : ¬ P 275 := fun opp => cl704 arg0 arg1 opp
  have u27 : ¬ P 279 := fun opp => cl720 opp arg0 u19
  have u28 : ¬ P 282 := fun opp => cl714 opp u26 u27 u22
  have u29 : ¬ P 281 := fun opp => cl722 opp u27 u26 arg2
  have u30 : ¬ P 59 := fun opp => cl723 opp u27 u26 arg0 arg2
  have u31 : ¬ P 58 := fun opp => cl724 opp u27 u26 arg0 arg2
  have u32 : P 62 := Classical.byContradiction fun opp => cl8 u16 u9 u15 u10 u14 u13 u12 u11 u31 u30 u8 u7 opp u6 u5 u4 u19 u3 u2 u1
  have u33 : P 159 := Classical.byContradiction fun opp => cl703 u32 opp u25 u24
  have u34 : ¬ P 280 := fun opp => cl477 u17 u33 opp
  have u35 : P 283 := Classical.byContradiction fun opp => cl21 u34 u29 u28 opp u18
  have u36 : ¬ P 211 := fun opp => cl206 opp u35
  have u37 : ¬ P 278 := fun opp => cl248 opp u35
  have u38 : ¬ P 207 := fun opp => cl353 opp u35
  have u39 : ¬ P 203 := fun opp => cl418 opp u35
  have u40 : ¬ P 204 := fun opp => cl603 u35 u26 opp u27 arg2 arg0
  have u41 : P 277 := Classical.byContradiction fun opp => cl20 u26 u22 opp u37 u27
  have u42 : P 212 := Classical.byContradiction fun opp => cl699 u40 u36 u23 opp u39 u38
  have u43 : ¬ P 99 := fun opp => cl209 opp u41
  have u44 : ¬ P 103 := fun opp => cl229 opp u41
  have u45 : ¬ P 107 := fun opp => cl447 opp arg0 u42
  exact cl708 u32 u45 u43 u44

private theorem rup726 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl209 : Clause209 P)
    (cl229 : Clause229 P)
    (cl708 : Clause708 P)
    (cl8 : Clause8 P)
    (cl208 : Clause208 P)
    (cl210 : Clause210 P)
    (cl212 : Clause212 P)
    (cl10 : Clause10 P) : Clause726 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 67 := fun opp => cl672 opp
  have u3 : ¬ P 65 := fun opp => cl90 opp
  have u4 : ¬ P 64 := fun opp => cl89 opp
  have u5 : ¬ P 63 := fun opp => cl697 opp
  have u6 : ¬ P 61 := fun opp => cl166 opp
  have u7 : ¬ P 60 := fun opp => cl165 opp
  have u8 : ¬ P 51 := fun opp => cl163 opp
  have u9 : ¬ P 53 := fun opp => cl126 opp
  have u10 : ¬ P 57 := fun opp => cl88 opp
  have u11 : ¬ P 56 := fun opp => cl87 opp
  have u12 : ¬ P 55 := fun opp => cl86 opp
  have u13 : ¬ P 54 := fun opp => cl85 opp
  have u14 : ¬ P 52 := fun opp => cl125 opp
  have u15 : ¬ P 50 := fun opp => cl84 opp
  have u16 : ¬ P 109 := fun opp => cl57 opp
  have u17 : ¬ P 108 := fun opp => cl56 opp
  have u18 : ¬ P 105 := fun opp => cl55 opp
  have u19 : ¬ P 104 := fun opp => cl54 opp
  have u20 : ¬ P 101 := fun opp => cl53 opp
  have u21 : ¬ P 100 := fun opp => cl52 opp
  have u22 : ¬ P 97 := fun opp => cl51 opp
  have u23 : ¬ P 96 := fun opp => cl50 opp
  have u24 : ¬ P 95 := fun opp => cl49 opp
  have u25 : ¬ P 94 := fun opp => cl48 opp
  have u26 : ¬ P 93 := fun opp => cl47 opp
  have u27 : ¬ P 92 := fun opp => cl46 opp
  have u28 : ¬ P 91 := fun opp => cl45 opp
  have u29 : ¬ P 90 := fun opp => cl44 opp
  have u30 : ¬ P 99 := fun opp => cl209 opp arg0
  have u31 : ¬ P 103 := fun opp => cl229 opp arg0
  have u32 : ¬ P 62 := fun opp => cl708 opp arg2 u30 u31
  have u33 : P 58 := Classical.byContradiction fun opp => cl8 u15 u8 u14 u9 u13 u12 u11 u10 opp arg1 u7 u6 u32 u5 u4 u3 arg3 u2 u1 u0
  have u34 : ¬ P 98 := fun opp => cl208 u33 opp
  have u35 : ¬ P 102 := fun opp => cl210 u33 opp
  have u36 : ¬ P 106 := fun opp => cl212 u33 opp
  exact cl10 u29 u28 u27 u26 u25 u24 u23 u22 u34 u30 u21 u20 u35 u31 u19 u18 u36 arg2 u17 u16

private theorem rup727 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl588 : Clause588 P)
    (cl475 : Clause475 P)
    (cl15 : Clause15 P) : Clause727 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 118 := fun opp => cl648 opp arg2 u0
  have u2 : ¬ P 191 := fun opp => cl711 opp u1
  have u3 : ¬ P 190 := fun opp => cl588 arg0 opp
  have u4 : ¬ P 192 := fun opp => cl475 arg1 opp arg0
  exact cl15 u3 u2 u4 u0 arg2

private theorem rup728 (P : Nat → Prop)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl249 : Clause249 P)
    (cl251 : Clause251 P)
    (cl8 : Clause8 P) : Clause728 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 69 := fun opp => cl97 opp
  have u1 : ¬ P 68 := fun opp => cl96 opp
  have u2 : ¬ P 67 := fun opp => cl672 opp
  have u3 : ¬ P 65 := fun opp => cl90 opp
  have u4 : ¬ P 64 := fun opp => cl89 opp
  have u5 : ¬ P 63 := fun opp => cl697 opp
  have u6 : ¬ P 61 := fun opp => cl166 opp
  have u7 : ¬ P 60 := fun opp => cl165 opp
  have u8 : ¬ P 51 := fun opp => cl163 opp
  have u9 : ¬ P 53 := fun opp => cl126 opp
  have u10 : ¬ P 57 := fun opp => cl88 opp
  have u11 : ¬ P 56 := fun opp => cl87 opp
  have u12 : ¬ P 55 := fun opp => cl86 opp
  have u13 : ¬ P 54 := fun opp => cl85 opp
  have u14 : ¬ P 52 := fun opp => cl125 opp
  have u15 : ¬ P 50 := fun opp => cl84 opp
  have u16 : ¬ P 58 := fun opp => cl249 opp arg0
  have u17 : ¬ P 62 := fun opp => cl251 opp arg0
  exact cl8 u15 u8 u14 u9 u13 u12 u11 u10 u16 arg1 u7 u6 u17 u5 u4 u3 arg2 u2 u1 u0

private theorem rup729 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl695 : Clause695 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl717 : Clause717 P)
    (cl725 : Clause725 P)
    (cl719 : Clause719 P)
    (cl290 : Clause290 P)
    (cl348 : Clause348 P)
    (cl726 : Clause726 P)
    (cl727 : Clause727 P)
    (cl728 : Clause728 P)
    (cl20 : Clause20 P)
    (cl493 : Clause493 P)
    (cl460 : Clause460 P)
    (cl706 : Clause706 P)
    (cl708 : Clause708 P)
    (cl8 : Clause8 P) : Clause729 P := by
  intro arg0 arg1
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u2 : ¬ P 69 := fun opp => cl97 opp
  have u3 : ¬ P 68 := fun opp => cl96 opp
  have u4 : ¬ P 67 := fun opp => cl672 opp
  have u5 : ¬ P 65 := fun opp => cl90 opp
  have u6 : ¬ P 64 := fun opp => cl89 opp
  have u7 : ¬ P 63 := fun opp => cl697 opp
  have u8 : ¬ P 61 := fun opp => cl166 opp
  have u9 : ¬ P 60 := fun opp => cl165 opp
  have u10 : ¬ P 51 := fun opp => cl163 opp
  have u11 : ¬ P 53 := fun opp => cl126 opp
  have u12 : ¬ P 57 := fun opp => cl88 opp
  have u13 : ¬ P 56 := fun opp => cl87 opp
  have u14 : ¬ P 55 := fun opp => cl86 opp
  have u15 : ¬ P 54 := fun opp => cl85 opp
  have u16 : ¬ P 52 := fun opp => cl125 opp
  have u17 : ¬ P 50 := fun opp => cl84 opp
  have u18 : ¬ P 118 := fun opp => cl648 opp arg1 u0
  have u19 : ¬ P 191 := fun opp => cl711 opp u18
  have u20 : ¬ P 276 := fun opp => cl593 opp u0 u19 arg1
  have u21 : ¬ P 66 := fun opp => cl717 opp arg0 arg1
  have u22 : ¬ P 123 := fun opp => cl725 opp arg0 arg1
  have u23 : P 119 := Classical.byContradiction fun opp => cl719 u22 opp arg1
  have u24 : ¬ P 107 := fun opp => cl290 opp u23
  have u25 : ¬ P 59 := fun opp => cl348 opp u23
  have u26 : ¬ P 277 := fun opp => cl726 opp u25 u24 u21
  have u27 : ¬ P 278 := fun opp => cl727 opp u23 arg1
  have u28 : ¬ P 279 := fun opp => cl728 opp u25 u21
  have u29 : P 275 := Classical.byContradiction fun opp => cl20 opp u20 u26 u27 u28
  have u30 : ¬ P 103 := fun opp => cl493 u1 opp u29
  have u31 : ¬ P 99 := fun opp => cl460 u1 opp u29
  have u32 : ¬ P 58 := fun opp => cl706 opp u24 u29
  have u33 : ¬ P 62 := fun opp => cl708 opp u24 u31 u30
  exact cl8 u17 u10 u16 u11 u15 u14 u13 u12 u32 u25 u9 u8 u33 u7 u6 u5 u21 u4 u3 u2

private theorem rup730 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl695 : Clause695 P)
    (cl675 : Clause675 P)
    (cl729 : Clause729 P)
    (cl345 : Clause345 P)
    (cl275 : Clause275 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl217 : Clause217 P)
    (cl354 : Clause354 P)
    (cl21 : Clause21 P)
    (cl564 : Clause564 P)
    (cl719 : Clause719 P)
    (cl198 : Clause198 P)
    (cl476 : Clause476 P)
    (cl727 : Clause727 P)
    (cl15 : Clause15 P)
    (cl317 : Clause317 P)
    (cl20 : Clause20 P)
    (cl252 : Clause252 P)
    (cl728 : Clause728 P) : Clause730 P := by
  intro arg0 arg1
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u2 : ¬ P 193 := fun opp => cl675 opp
  have u3 : P 264 := Classical.byContradiction fun opp => cl729 opp arg1
  have u4 : ¬ P 281 := fun opp => cl345 u3 opp
  have u5 : ¬ P 282 := fun opp => cl275 u3 opp
  have u6 : ¬ P 118 := fun opp => cl648 opp arg1 u2
  have u7 : ¬ P 191 := fun opp => cl711 opp u6
  have u8 : ¬ P 276 := fun opp => cl593 opp u2 u7 arg1
  have u9 : ¬ P 283 := fun opp => cl217 arg0 opp
  have u10 : ¬ P 123 := fun opp => cl354 opp arg0
  have u11 : P 280 := Classical.byContradiction fun opp => cl21 opp u4 u5 u9 u0
  have u12 : ¬ P 275 := fun opp => cl564 opp u5 u9
  have u13 : P 119 := Classical.byContradiction fun opp => cl719 u10 opp arg1
  have u14 : ¬ P 190 := fun opp => cl198 opp u11
  have u15 : ¬ P 59 := fun opp => cl476 u1 opp u11
  have u16 : ¬ P 278 := fun opp => cl727 opp u13 arg1
  have u17 : P 192 := Classical.byContradiction fun opp => cl15 u14 u7 opp u2 arg1
  have u18 : ¬ P 277 := fun opp => cl317 u17 opp
  have u19 : P 279 := Classical.byContradiction fun opp => cl20 u12 u8 u18 u16 opp
  have u20 : ¬ P 66 := fun opp => cl252 opp u19
  exact cl728 u19 u15 u20

private theorem rup731 (P : Nat → Prop)
    (cl720 : Clause720 P)
    (cl728 : Clause728 P)
    (cl719 : Clause719 P)
    (cl348 : Clause348 P) : Clause731 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 123 := fun opp => cl720 arg0 opp arg1
  have u1 : P 59 := Classical.byContradiction fun opp => cl728 arg0 opp arg1
  have u2 : P 119 := Classical.byContradiction fun opp => cl719 u0 opp arg2
  exact cl348 u1 u2

private theorem rup732 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl731 : Clause731 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl290 : Clause290 P)
    (cl348 : Clause348 P)
    (cl727 : Clause727 P)
    (cl726 : Clause726 P)
    (cl20 : Clause20 P) : Clause732 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 279 := fun opp => cl731 opp arg2 arg3
  have u2 : ¬ P 118 := fun opp => cl648 opp arg3 u0
  have u3 : ¬ P 191 := fun opp => cl711 opp u2
  have u4 : ¬ P 276 := fun opp => cl593 opp u0 u3 arg3
  have u5 : ¬ P 107 := fun opp => cl290 opp arg0
  have u6 : ¬ P 59 := fun opp => cl348 opp arg0
  have u7 : ¬ P 278 := fun opp => cl727 opp arg0 arg3
  have u8 : ¬ P 277 := fun opp => cl726 opp u6 u5 arg2
  exact cl20 arg1 u4 u8 u7 u1

private theorem rup733 (P : Nat → Prop)
    (cl675 : Clause675 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl695 : Clause695 P)
    (cl561 : Clause561 P)
    (cl731 : Clause731 P)
    (cl729 : Clause729 P)
    (cl345 : Clause345 P)
    (cl275 : Clause275 P)
    (cl648 : Clause648 P)
    (cl711 : Clause711 P)
    (cl593 : Clause593 P)
    (cl732 : Clause732 P)
    (cl719 : Clause719 P)
    (cl203 : Clause203 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl723 : Clause723 P)
    (cl724 : Clause724 P)
    (cl8 : Clause8 P)
    (cl703 : Clause703 P)
    (cl477 : Clause477 P)
    (cl21 : Clause21 P)
    (cl206 : Clause206 P)
    (cl248 : Clause248 P)
    (cl353 : Clause353 P)
    (cl418 : Clause418 P)
    (cl603 : Clause603 P)
    (cl20 : Clause20 P)
    (cl699 : Clause699 P)
    (cl726 : Clause726 P)
    (cl447 : Clause447 P) : Clause733 P := by
  intro arg0 arg1 arg2
  have u0 : ¬ P 193 := fun opp => cl675 opp
  have u1 : ¬ P 69 := fun opp => cl97 opp
  have u2 : ¬ P 68 := fun opp => cl96 opp
  have u3 : ¬ P 67 := fun opp => cl672 opp
  have u4 : ¬ P 65 := fun opp => cl90 opp
  have u5 : ¬ P 64 := fun opp => cl89 opp
  have u6 : ¬ P 63 := fun opp => cl697 opp
  have u7 : ¬ P 61 := fun opp => cl166 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 51 := fun opp => cl163 opp
  have u10 : ¬ P 53 := fun opp => cl126 opp
  have u11 : ¬ P 57 := fun opp => cl88 opp
  have u12 : ¬ P 56 := fun opp => cl87 opp
  have u13 : ¬ P 55 := fun opp => cl86 opp
  have u14 : ¬ P 54 := fun opp => cl85 opp
  have u15 : ¬ P 52 := fun opp => cl125 opp
  have u16 : ¬ P 50 := fun opp => cl84 opp
  have u17 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u18 : ¬ P 284 := fun opp => cl561 opp
  have u19 : ¬ P 279 := fun opp => cl731 opp arg1 arg2
  have u20 : P 264 := Classical.byContradiction fun opp => cl729 opp arg2
  have u21 : ¬ P 281 := fun opp => cl345 u20 opp
  have u22 : ¬ P 282 := fun opp => cl275 u20 opp
  have u23 : ¬ P 118 := fun opp => cl648 opp arg2 u0
  have u24 : ¬ P 191 := fun opp => cl711 opp u23
  have u25 : ¬ P 276 := fun opp => cl593 opp u0 u24 arg2
  have u26 : ¬ P 119 := fun opp => cl732 opp arg0 arg1 arg2
  have u27 : P 123 := Classical.byContradiction fun opp => cl719 opp u26 arg2
  have u28 : ¬ P 208 := fun opp => cl203 u27 opp
  have u29 : ¬ P 163 := fun opp => cl293 u27 opp
  have u30 : ¬ P 167 := fun opp => cl297 u27 opp
  have u31 : ¬ P 59 := fun opp => cl723 opp u19 arg0 u27 arg2
  have u32 : ¬ P 58 := fun opp => cl724 opp u19 arg0 u27 arg2
  have u33 : P 62 := Classical.byContradiction fun opp => cl8 u16 u9 u15 u10 u14 u13 u12 u11 u32 u31 u8 u7 opp u6 u5 u4 arg1 u3 u2 u1
  have u34 : P 159 := Classical.byContradiction fun opp => cl703 u33 opp u30 u29
  have u35 : ¬ P 280 := fun opp => cl477 u17 u34 opp
  have u36 : P 283 := Classical.byContradiction fun opp => cl21 u35 u21 u22 opp u18
  have u37 : ¬ P 211 := fun opp => cl206 opp u36
  have u38 : ¬ P 278 := fun opp => cl248 opp u36
  have u39 : ¬ P 207 := fun opp => cl353 opp u36
  have u40 : ¬ P 203 := fun opp => cl418 opp u36
  have u41 : ¬ P 204 := fun opp => cl603 u36 arg0 opp u19 arg2 u27
  have u42 : P 277 := Classical.byContradiction fun opp => cl20 arg0 u25 opp u38 u19
  have u43 : P 212 := Classical.byContradiction fun opp => cl699 u41 u37 u28 opp u40 u39
  have u44 : P 107 := Classical.byContradiction fun opp => cl726 u42 u31 opp arg1
  exact cl447 u44 u27 u43

private theorem rup734 (P : Nat → Prop)
    (cl695 : Clause695 P)
    (cl97 : Clause97 P)
    (cl96 : Clause96 P)
    (cl672 : Clause672 P)
    (cl90 : Clause90 P)
    (cl89 : Clause89 P)
    (cl697 : Clause697 P)
    (cl166 : Clause166 P)
    (cl165 : Clause165 P)
    (cl163 : Clause163 P)
    (cl126 : Clause126 P)
    (cl88 : Clause88 P)
    (cl87 : Clause87 P)
    (cl86 : Clause86 P)
    (cl85 : Clause85 P)
    (cl125 : Clause125 P)
    (cl84 : Clause84 P)
    (cl463 : Clause463 P)
    (cl293 : Clause293 P)
    (cl297 : Clause297 P)
    (cl468 : Clause468 P)
    (cl701 : Clause701 P)
    (cl703 : Clause703 P)
    (cl8 : Clause8 P) : Clause734 P := by
  intro arg0 arg1 arg2
  have u0 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u1 : ¬ P 69 := fun opp => cl97 opp
  have u2 : ¬ P 68 := fun opp => cl96 opp
  have u3 : ¬ P 67 := fun opp => cl672 opp
  have u4 : ¬ P 65 := fun opp => cl90 opp
  have u5 : ¬ P 64 := fun opp => cl89 opp
  have u6 : ¬ P 63 := fun opp => cl697 opp
  have u7 : ¬ P 61 := fun opp => cl166 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 51 := fun opp => cl163 opp
  have u10 : ¬ P 53 := fun opp => cl126 opp
  have u11 : ¬ P 57 := fun opp => cl88 opp
  have u12 : ¬ P 56 := fun opp => cl87 opp
  have u13 : ¬ P 55 := fun opp => cl86 opp
  have u14 : ¬ P 54 := fun opp => cl85 opp
  have u15 : ¬ P 52 := fun opp => cl125 opp
  have u16 : ¬ P 50 := fun opp => cl84 opp
  have u17 : ¬ P 59 := fun opp => cl463 u0 opp arg1
  have u18 : ¬ P 163 := fun opp => cl293 arg0 opp
  have u19 : ¬ P 167 := fun opp => cl297 arg0 opp
  have u20 : ¬ P 159 := fun opp => cl468 arg0 opp arg1
  have u21 : ¬ P 58 := fun opp => cl701 opp u20 u19 u18
  have u22 : ¬ P 62 := fun opp => cl703 opp u20 u19 u18
  exact cl8 u16 u9 u15 u10 u14 u13 u12 u11 u21 u17 u8 u7 u22 u6 u5 u4 arg2 u3 u2 u1

private theorem rup735 (P : Nat → Prop)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl697 : Clause697 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl672 : Clause672 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl695 : Clause695 P)
    (cl733 : Clause733 P)
    (cl463 : Clause463 P)
    (cl493 : Clause493 P)
    (cl460 : Clause460 P)
    (cl734 : Clause734 P)
    (cl719 : Clause719 P)
    (cl290 : Clause290 P)
    (cl708 : Clause708 P)
    (cl706 : Clause706 P)
    (cl8 : Clause8 P) : Clause735 P := by
  intro arg0 arg1
  have u0 : ¬ P 50 := fun opp => cl84 opp
  have u1 : ¬ P 52 := fun opp => cl125 opp
  have u2 : ¬ P 54 := fun opp => cl85 opp
  have u3 : ¬ P 55 := fun opp => cl86 opp
  have u4 : ¬ P 56 := fun opp => cl87 opp
  have u5 : ¬ P 57 := fun opp => cl88 opp
  have u6 : ¬ P 53 := fun opp => cl126 opp
  have u7 : ¬ P 51 := fun opp => cl163 opp
  have u8 : ¬ P 60 := fun opp => cl165 opp
  have u9 : ¬ P 61 := fun opp => cl166 opp
  have u10 : ¬ P 63 := fun opp => cl697 opp
  have u11 : ¬ P 64 := fun opp => cl89 opp
  have u12 : ¬ P 65 := fun opp => cl90 opp
  have u13 : ¬ P 67 := fun opp => cl672 opp
  have u14 : ¬ P 68 := fun opp => cl96 opp
  have u15 : ¬ P 69 := fun opp => cl97 opp
  have u16 : P 47 := Classical.byContradiction fun opp => cl695 opp
  have u17 : P 275 := Classical.byContradiction fun opp => cl733 opp arg0 arg1
  have u18 : ¬ P 59 := fun opp => cl463 u16 opp u17
  have u19 : ¬ P 103 := fun opp => cl493 u16 opp u17
  have u20 : ¬ P 99 := fun opp => cl460 u16 opp u17
  have u21 : ¬ P 123 := fun opp => cl734 opp u17 arg0
  have u22 : P 119 := Classical.byContradiction fun opp => cl719 u21 opp arg1
  have u23 : ¬ P 107 := fun opp => cl290 opp u22
  have u24 : ¬ P 62 := fun opp => cl708 opp u23 u20 u19
  have u25 : ¬ P 58 := fun opp => cl706 opp u23 u17
  exact cl8 u0 u7 u1 u6 u2 u3 u4 u5 u25 u18 u8 u9 u24 u10 u11 u12 arg0 u13 u14 u15

private theorem rup736 (P : Nat → Prop)
    (cl219 : Clause219 P)
    (cl355 : Clause355 P)
    (cl719 : Clause719 P) : Clause736 P := by
  intro arg0 arg1
  have u0 : ¬ P 123 := fun opp => cl219 opp arg0
  have u1 : ¬ P 119 := fun opp => cl355 opp arg0
  exact cl719 u0 u1 arg1

private theorem rup737 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl729 : Clause729 P)
    (cl272 : Clause272 P)
    (cl730 : Clause730 P)
    (cl735 : Clause735 P)
    (cl218 : Clause218 P)
    (cl736 : Clause736 P)
    (cl444 : Clause444 P)
    (cl710 : Clause710 P)
    (cl443 : Clause443 P) : Clause737 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u1 : P 264 := Classical.byContradiction fun opp => cl729 opp arg0
  have u2 : ¬ P 244 := fun opp => cl272 opp u1
  have u3 : ¬ P 248 := fun opp => cl730 opp arg0
  have u4 : P 66 := Classical.byContradiction fun opp => cl735 opp arg0
  have u5 : ¬ P 251 := fun opp => cl218 u4 opp
  have u6 : ¬ P 252 := fun opp => cl736 opp arg0
  have u7 : ¬ P 247 := fun opp => cl444 u0 u4 opp
  have u8 : P 243 := Classical.byContradiction fun opp => cl710 u5 u6 u7 opp u2 u3
  exact cl443 u0 u4 u8

private theorem rup738 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl192 : Clause192 P) : Clause738 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl192 arg0 u0

private theorem rup739 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl327 : Clause327 P) : Clause739 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl327 arg0 u0

private theorem rup740 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl328 : Clause328 P) : Clause740 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl328 arg0 u0

private theorem rup741 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl329 : Clause329 P) : Clause741 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl329 arg0 u0

private theorem rup742 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl330 : Clause330 P) : Clause742 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl330 arg0 u0

private theorem rup743 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl333 : Clause333 P) : Clause743 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl333 arg0 u0

private theorem rup744 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl334 : Clause334 P) : Clause744 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl334 arg0 u0

private theorem rup745 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl335 : Clause335 P) : Clause745 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl335 arg0 u0

private theorem rup746 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl413 : Clause413 P) : Clause746 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl413 arg0 u0

private theorem rup747 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl414 : Clause414 P) : Clause747 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl414 arg0 u0

private theorem rup748 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl415 : Clause415 P) : Clause748 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl415 arg0 u0

private theorem rup749 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl416 : Clause416 P) : Clause749 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl416 arg0 u0

private theorem rup750 (P : Nat → Prop)
    (cl737 : Clause737 P)
    (cl681 : Clause681 P)
    (cl495 : Clause495 P) : Clause750 P := by
  intro arg0
  have u0 : P 194 := Classical.byContradiction fun opp => cl737 opp
  have u1 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl495 u1 u0 arg0

private theorem rup751 (P : Nat → Prop)
    (cl741 : Clause741 P)
    (cl711 : Clause711 P) : Clause751 P := by
  intro arg0
  have u0 : ¬ P 118 := fun opp => cl741 opp
  exact cl711 arg0 u0

private theorem rup752 (P : Nat → Prop)
    (cl747 : Clause747 P)
    (cl84 : Clause84 P)
    (cl125 : Clause125 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl126 : Clause126 P)
    (cl163 : Clause163 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl697 : Clause697 P)
    (cl739 : Clause739 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl672 : Clause672 P)
    (cl740 : Clause740 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl8 : Clause8 P) : Clause752 P := by
  intro arg0
  have u0 : ¬ P 58 := fun opp => cl747 opp
  have u1 : ¬ P 50 := fun opp => cl84 opp
  have u2 : ¬ P 52 := fun opp => cl125 opp
  have u3 : ¬ P 54 := fun opp => cl85 opp
  have u4 : ¬ P 55 := fun opp => cl86 opp
  have u5 : ¬ P 56 := fun opp => cl87 opp
  have u6 : ¬ P 57 := fun opp => cl88 opp
  have u7 : ¬ P 53 := fun opp => cl126 opp
  have u8 : ¬ P 51 := fun opp => cl163 opp
  have u9 : ¬ P 60 := fun opp => cl165 opp
  have u10 : ¬ P 61 := fun opp => cl166 opp
  have u11 : ¬ P 63 := fun opp => cl697 opp
  have u12 : ¬ P 62 := fun opp => cl739 opp
  have u13 : ¬ P 64 := fun opp => cl89 opp
  have u14 : ¬ P 65 := fun opp => cl90 opp
  have u15 : ¬ P 67 := fun opp => cl672 opp
  have u16 : ¬ P 66 := fun opp => cl740 opp
  have u17 : ¬ P 68 := fun opp => cl96 opp
  have u18 : ¬ P 69 := fun opp => cl97 opp
  exact cl8 u1 u8 u2 u7 u3 u4 u5 u6 u0 arg0 u9 u10 u12 u11 u13 u14 u16 u15 u17 u18

private theorem rup753 (P : Nat → Prop)
    (cl752 : Clause752 P)
    (cl337 : Clause337 P) : Clause753 P := by
  intro arg0
  have u0 : P 59 := Classical.byContradiction fun opp => cl752 opp
  exact cl337 u0 arg0

private theorem rup754 (P : Nat → Prop)
    (cl752 : Clause752 P)
    (cl340 : Clause340 P) : Clause754 P := by
  intro arg0
  have u0 : P 59 := Classical.byContradiction fun opp => cl752 opp
  exact cl340 u0 arg0

private theorem rup755 (P : Nat → Prop)
    (cl752 : Clause752 P)
    (cl348 : Clause348 P) : Clause755 P := by
  intro arg0
  have u0 : P 59 := Classical.byContradiction fun opp => cl752 opp
  exact cl348 u0 arg0

private theorem rup756 (P : Nat → Prop)
    (cl752 : Clause752 P)
    (cl695 : Clause695 P)
    (cl463 : Clause463 P) : Clause756 P := by
  intro arg0
  have u0 : P 59 := Classical.byContradiction fun opp => cl752 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl463 u1 u0 arg0

private theorem rup757 (P : Nat → Prop)
    (cl752 : Clause752 P)
    (cl695 : Clause695 P)
    (cl476 : Clause476 P) : Clause757 P := by
  intro arg0
  have u0 : P 59 := Classical.byContradiction fun opp => cl752 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl476 u1 u0 arg0

private theorem rup758 (P : Nat → Prop)
    (cl755 : Clause755 P)
    (cl698 : Clause698 P)
    (cl737 : Clause737 P)
    (cl645 : Clause645 P) : Clause758 P := by
  intro arg0
  have u0 : ¬ P 119 := fun opp => cl755 opp
  have u1 : ¬ P 127 := fun opp => cl698 opp
  have u2 : P 194 := Classical.byContradiction fun opp => cl737 opp
  exact cl645 u2 u1 arg0 u0

private theorem rup759 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl203 : Clause203 P) : Clause759 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl203 u0 arg0

private theorem rup760 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl219 : Clause219 P) : Clause760 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl219 u0 arg0

private theorem rup761 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl226 : Clause226 P) : Clause761 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl226 arg0 u0

private theorem rup762 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl238 : Clause238 P) : Clause762 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl238 u0 arg0

private theorem rup763 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl277 : Clause277 P) : Clause763 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl277 u0 arg0

private theorem rup764 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl293 : Clause293 P) : Clause764 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl293 u0 arg0

private theorem rup765 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl297 : Clause297 P) : Clause765 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl297 u0 arg0

private theorem rup766 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl354 : Clause354 P) : Clause766 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  exact cl354 u0 arg0

private theorem rup767 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl695 : Clause695 P)
    (cl485 : Clause485 P) : Clause767 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl485 u1 u0 arg0

private theorem rup768 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl695 : Clause695 P)
    (cl478 : Clause478 P) : Clause768 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  have u1 : P 47 := Classical.byContradiction fun opp => cl695 opp
  exact cl478 u1 u0 arg0

private theorem rup769 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl740 : Clause740 P)
    (cl720 : Clause720 P) : Clause769 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  have u1 : ¬ P 66 := fun opp => cl740 opp
  exact cl720 arg0 u0 u1

private theorem rup770 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl752 : Clause752 P)
    (cl446 : Clause446 P) : Clause770 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  have u1 : P 59 := Classical.byContradiction fun opp => cl752 opp
  exact cl446 u1 u0 arg0

private theorem rup771 (P : Nat → Prop)
    (cl758 : Clause758 P)
    (cl752 : Clause752 P)
    (cl467 : Clause467 P) : Clause771 P := by
  intro arg0
  have u0 : P 123 := Classical.byContradiction fun opp => cl758 opp
  have u1 : P 59 := Classical.byContradiction fun opp => cl752 opp
  exact cl467 u1 u0 arg0

private theorem rup772 (P : Nat → Prop)
    (cl769 : Clause769 P)
    (cl756 : Clause756 P)
    (cl754 : Clause754 P)
    (cl714 : Clause714 P) : Clause772 P := by
  intro arg0
  have u0 : ¬ P 279 := fun opp => cl769 opp
  have u1 : ¬ P 275 := fun opp => cl756 opp
  have u2 : ¬ P 276 := fun opp => cl754 opp
  exact cl714 arg0 u1 u0 u2

private theorem rup773 (P : Nat → Prop)
    (cl750 : Clause750 P)
    (cl763 : Clause763 P)
    (cl771 : Clause771 P)
    (cl770 : Clause770 P)
    (cl759 : Clause759 P)
    (cl757 : Clause757 P)
    (cl772 : Clause772 P)
    (cl561 : Clause561 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl767 : Clause767 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl768 : Clause768 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl341 : Clause341 P)
    (cl201 : Clause201 P)
    (cl202 : Clause202 P)
    (cl699 : Clause699 P)
    (cl442 : Clause442 P)
    (cl21 : Clause21 P)
    (cl345 : Clause345 P)
    (cl242 : Clause242 P)
    (cl573 : Clause573 P)
    (cl279 : Clause279 P)
    (cl280 : Clause280 P)
    (cl19 : Clause19 P) : Clause773 P := by
  intro arg0 arg1
  have u0 : ¬ P 223 := fun opp => cl750 opp
  have u1 : ¬ P 228 := fun opp => cl763 opp
  have u2 : ¬ P 232 := fun opp => cl771 opp
  have u3 : ¬ P 212 := fun opp => cl770 opp
  have u4 : ¬ P 208 := fun opp => cl759 opp
  have u5 : ¬ P 280 := fun opp => cl757 opp
  have u6 : ¬ P 282 := fun opp => cl772 opp
  have u7 : ¬ P 284 := fun opp => cl561 opp
  have u8 : ¬ P 274 := fun opp => cl177 opp
  have u9 : ¬ P 273 := fun opp => cl176 opp
  have u10 : ¬ P 268 := fun opp => cl767 opp
  have u11 : ¬ P 270 := fun opp => cl158 opp
  have u12 : ¬ P 269 := fun opp => cl157 opp
  have u13 : ¬ P 272 := fun opp => cl768 opp
  have u14 : ¬ P 266 := fun opp => cl156 opp
  have u15 : ¬ P 265 := fun opp => cl155 opp
  have u16 : ¬ P 262 := fun opp => cl138 opp
  have u17 : ¬ P 261 := fun opp => cl137 opp
  have u18 : ¬ P 260 := fun opp => cl136 opp
  have u19 : ¬ P 259 := fun opp => cl135 opp
  have u20 : ¬ P 258 := fun opp => cl134 opp
  have u21 : ¬ P 257 := fun opp => cl133 opp
  have u22 : ¬ P 256 := fun opp => cl132 opp
  have u23 : ¬ P 255 := fun opp => cl131 opp
  have u24 : ¬ P 211 := fun opp => cl341 opp arg1
  have u25 : ¬ P 203 := fun opp => cl201 opp arg1
  have u26 : ¬ P 207 := fun opp => cl202 opp arg1
  have u27 : P 204 := Classical.byContradiction fun opp => cl699 opp u24 u4 u3 u25 u26
  have u28 : ¬ P 283 := fun opp => cl442 u27 arg1 opp
  have u29 : P 281 := Classical.byContradiction fun opp => cl21 u5 opp u6 u28 u7
  have u30 : ¬ P 264 := fun opp => cl345 opp u29
  have u31 : ¬ P 224 := fun opp => cl242 u27 opp
  have u32 : ¬ P 271 := fun opp => cl573 opp u31 u0 u2 u1
  have u33 : ¬ P 263 := fun opp => cl279 arg0 opp
  have u34 : ¬ P 267 := fun opp => cl280 arg0 opp
  exact cl19 u23 u22 u21 u20 u19 u18 u17 u16 u33 u30 u15 u14 u34 u10 u12 u11 u32 u13 u9 u8

private theorem rup774 (P : Nat → Prop)
    (cl750 : Clause750 P)
    (cl763 : Clause763 P)
    (cl771 : Clause771 P)
    (cl770 : Clause770 P)
    (cl759 : Clause759 P)
    (cl757 : Clause757 P)
    (cl772 : Clause772 P)
    (cl561 : Clause561 P)
    (cl681 : Clause681 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl767 : Clause767 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl768 : Clause768 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl341 : Clause341 P)
    (cl201 : Clause201 P)
    (cl202 : Clause202 P)
    (cl699 : Clause699 P)
    (cl442 : Clause442 P)
    (cl21 : Clause21 P)
    (cl345 : Clause345 P)
    (cl242 : Clause242 P)
    (cl573 : Clause573 P)
    (cl451 : Clause451 P)
    (cl453 : Clause453 P)
    (cl19 : Clause19 P) : Clause774 P := by
  intro arg0 arg1
  have u0 : ¬ P 223 := fun opp => cl750 opp
  have u1 : ¬ P 228 := fun opp => cl763 opp
  have u2 : ¬ P 232 := fun opp => cl771 opp
  have u3 : ¬ P 212 := fun opp => cl770 opp
  have u4 : ¬ P 208 := fun opp => cl759 opp
  have u5 : ¬ P 280 := fun opp => cl757 opp
  have u6 : ¬ P 282 := fun opp => cl772 opp
  have u7 : ¬ P 284 := fun opp => cl561 opp
  have u8 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u9 : ¬ P 274 := fun opp => cl177 opp
  have u10 : ¬ P 273 := fun opp => cl176 opp
  have u11 : ¬ P 268 := fun opp => cl767 opp
  have u12 : ¬ P 270 := fun opp => cl158 opp
  have u13 : ¬ P 269 := fun opp => cl157 opp
  have u14 : ¬ P 272 := fun opp => cl768 opp
  have u15 : ¬ P 266 := fun opp => cl156 opp
  have u16 : ¬ P 265 := fun opp => cl155 opp
  have u17 : ¬ P 262 := fun opp => cl138 opp
  have u18 : ¬ P 261 := fun opp => cl137 opp
  have u19 : ¬ P 260 := fun opp => cl136 opp
  have u20 : ¬ P 259 := fun opp => cl135 opp
  have u21 : ¬ P 258 := fun opp => cl134 opp
  have u22 : ¬ P 257 := fun opp => cl133 opp
  have u23 : ¬ P 256 := fun opp => cl132 opp
  have u24 : ¬ P 255 := fun opp => cl131 opp
  have u25 : ¬ P 211 := fun opp => cl341 opp arg1
  have u26 : ¬ P 203 := fun opp => cl201 opp arg1
  have u27 : ¬ P 207 := fun opp => cl202 opp arg1
  have u28 : P 204 := Classical.byContradiction fun opp => cl699 opp u25 u4 u3 u26 u27
  have u29 : ¬ P 283 := fun opp => cl442 u28 arg1 opp
  have u30 : P 281 := Classical.byContradiction fun opp => cl21 u5 opp u6 u29 u7
  have u31 : ¬ P 264 := fun opp => cl345 opp u30
  have u32 : ¬ P 224 := fun opp => cl242 u28 opp
  have u33 : ¬ P 271 := fun opp => cl573 opp u32 u0 u2 u1
  have u34 : ¬ P 263 := fun opp => cl451 u8 arg0 opp
  have u35 : ¬ P 267 := fun opp => cl453 u8 arg0 opp
  exact cl19 u24 u23 u22 u21 u20 u19 u18 u17 u34 u31 u16 u15 u35 u11 u13 u12 u33 u14 u10 u9

private theorem rup775 (P : Nat → Prop)
    (cl759 : Clause759 P)
    (cl770 : Clause770 P)
    (cl771 : Clause771 P)
    (cl763 : Clause763 P)
    (cl750 : Clause750 P)
    (cl561 : Clause561 P)
    (cl772 : Clause772 P)
    (cl757 : Clause757 P)
    (cl583 : Clause583 P)
    (cl680 : Clause680 P)
    (cl584 : Clause584 P)
    (cl582 : Clause582 P)
    (cl689 : Clause689 P)
    (cl57 : Clause57 P)
    (cl56 : Clause56 P)
    (cl55 : Clause55 P)
    (cl54 : Clause54 P)
    (cl53 : Clause53 P)
    (cl52 : Clause52 P)
    (cl51 : Clause51 P)
    (cl50 : Clause50 P)
    (cl49 : Clause49 P)
    (cl48 : Clause48 P)
    (cl47 : Clause47 P)
    (cl46 : Clause46 P)
    (cl45 : Clause45 P)
    (cl44 : Clause44 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl767 : Clause767 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl768 : Clause768 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl201 : Clause201 P)
    (cl202 : Clause202 P)
    (cl341 : Clause341 P)
    (cl699 : Clause699 P)
    (cl242 : Clause242 P)
    (cl442 : Clause442 P)
    (cl573 : Clause573 P)
    (cl21 : Clause21 P)
    (cl345 : Clause345 P)
    (cl441 : Clause441 P)
    (cl522 : Clause522 P)
    (cl396 : Clause396 P)
    (cl397 : Clause397 P)
    (cl4 : Clause4 P)
    (cl773 : Clause773 P)
    (cl774 : Clause774 P)
    (cl10 : Clause10 P)
    (cl281 : Clause281 P)
    (cl491 : Clause491 P)
    (cl19 : Clause19 P) : Clause775 P := by
  intro arg0 arg1 arg2 arg3
  have u0 : ¬ P 208 := fun opp => cl759 opp
  have u1 : ¬ P 212 := fun opp => cl770 opp
  have u2 : ¬ P 232 := fun opp => cl771 opp
  have u3 : ¬ P 228 := fun opp => cl763 opp
  have u4 : ¬ P 223 := fun opp => cl750 opp
  have u5 : ¬ P 284 := fun opp => cl561 opp
  have u6 : ¬ P 282 := fun opp => cl772 opp
  have u7 : ¬ P 280 := fun opp => cl757 opp
  have u8 : ¬ P 4 := fun opp => cl583 opp
  have u9 : ¬ P 6 := fun opp => cl680 opp
  have u10 : ¬ P 9 := fun opp => cl584 opp
  have u11 : ¬ P 19 := fun opp => cl582 opp
  have u12 : ¬ P 18 := fun opp => cl689 opp
  have u13 : ¬ P 109 := fun opp => cl57 opp
  have u14 : ¬ P 108 := fun opp => cl56 opp
  have u15 : ¬ P 105 := fun opp => cl55 opp
  have u16 : ¬ P 104 := fun opp => cl54 opp
  have u17 : ¬ P 101 := fun opp => cl53 opp
  have u18 : ¬ P 100 := fun opp => cl52 opp
  have u19 : ¬ P 97 := fun opp => cl51 opp
  have u20 : ¬ P 96 := fun opp => cl50 opp
  have u21 : ¬ P 95 := fun opp => cl49 opp
  have u22 : ¬ P 94 := fun opp => cl48 opp
  have u23 : ¬ P 93 := fun opp => cl47 opp
  have u24 : ¬ P 92 := fun opp => cl46 opp
  have u25 : ¬ P 91 := fun opp => cl45 opp
  have u26 : ¬ P 90 := fun opp => cl44 opp
  have u27 : ¬ P 274 := fun opp => cl177 opp
  have u28 : ¬ P 273 := fun opp => cl176 opp
  have u29 : ¬ P 268 := fun opp => cl767 opp
  have u30 : ¬ P 270 := fun opp => cl158 opp
  have u31 : ¬ P 269 := fun opp => cl157 opp
  have u32 : ¬ P 272 := fun opp => cl768 opp
  have u33 : ¬ P 266 := fun opp => cl156 opp
  have u34 : ¬ P 265 := fun opp => cl155 opp
  have u35 : ¬ P 262 := fun opp => cl138 opp
  have u36 : ¬ P 261 := fun opp => cl137 opp
  have u37 : ¬ P 260 := fun opp => cl136 opp
  have u38 : ¬ P 259 := fun opp => cl135 opp
  have u39 : ¬ P 258 := fun opp => cl134 opp
  have u40 : ¬ P 257 := fun opp => cl133 opp
  have u41 : ¬ P 256 := fun opp => cl132 opp
  have u42 : ¬ P 255 := fun opp => cl131 opp
  have u43 : ¬ P 203 := fun opp => cl201 opp arg0
  have u44 : ¬ P 207 := fun opp => cl202 opp arg0
  have u45 : ¬ P 211 := fun opp => cl341 opp arg0
  have u46 : P 204 := Classical.byContradiction fun opp => cl699 opp u45 u0 u1 u43 u44
  have u47 : ¬ P 224 := fun opp => cl242 u46 opp
  have u48 : ¬ P 283 := fun opp => cl442 u46 arg0 opp
  have u49 : ¬ P 271 := fun opp => cl573 opp u47 u4 u2 u3
  have u50 : P 281 := Classical.byContradiction fun opp => cl21 u7 opp u6 u48 u5
  have u51 : ¬ P 264 := fun opp => cl345 opp u50
  have u52 : ¬ P 0 := fun opp => cl441 opp arg0 u50
  have u53 : P 5 := Classical.byContradiction fun opp => cl522 u9 u52 u8 opp u10
  have u54 : ¬ P 15 := fun opp => cl396 u53 opp
  have u55 : ¬ P 16 := fun opp => cl397 u53 opp
  have u56 : P 17 := Classical.byContradiction fun opp => cl4 u54 u55 opp u12 u11
  have u57 : ¬ P 98 := fun opp => cl773 opp arg0
  have u58 : ¬ P 106 := fun opp => cl774 opp arg0
  have u59 : P 102 := Classical.byContradiction fun opp => cl10 u26 u25 u24 u23 u22 u21 u20 u19 u57 arg2 u18 u17 opp arg1 u16 u15 u58 arg3 u14 u13
  have u60 : ¬ P 267 := fun opp => cl281 u59 opp
  have u61 : ¬ P 263 := fun opp => cl491 u56 u59 opp
  exact cl19 u42 u41 u40 u39 u38 u37 u36 u35 u61 u51 u34 u33 u60 u29 u31 u30 u49 u32 u28 u27

private theorem rup776 (P : Nat → Prop)
    (cl561 : Clause561 P)
    (cl772 : Clause772 P)
    (cl757 : Clause757 P)
    (cl248 : Clause248 P)
    (cl721 : Clause721 P)
    (cl21 : Clause21 P) : Clause776 P := by
  intro arg0
  have u0 : ¬ P 284 := fun opp => cl561 opp
  have u1 : ¬ P 282 := fun opp => cl772 opp
  have u2 : ¬ P 280 := fun opp => cl757 opp
  have u3 : ¬ P 283 := fun opp => cl248 arg0 opp
  have u4 : ¬ P 281 := fun opp => cl721 arg0 opp
  exact cl21 u2 u4 u1 u3 u0

private theorem rup777 (P : Nat → Prop)
    (cl776 : Clause776 P)
    (cl756 : Clause756 P)
    (cl754 : Clause754 P)
    (cl769 : Clause769 P)
    (cl20 : Clause20 P) : Clause777 P := by
  intro arg0
  have u0 : ¬ P 278 := fun opp => cl776 opp
  have u1 : ¬ P 275 := fun opp => cl756 opp
  have u2 : ¬ P 276 := fun opp => cl754 opp
  have u3 : ¬ P 279 := fun opp => cl769 opp
  exact cl20 u1 u2 arg0 u0 u3

private theorem rup778 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl201 : Clause201 P) : Clause778 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl201 arg0 u0

private theorem rup779 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl202 : Clause202 P) : Clause779 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl202 arg0 u0

private theorem rup780 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl209 : Clause209 P) : Clause780 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl209 arg0 u0

private theorem rup781 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl229 : Clause229 P) : Clause781 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl229 arg0 u0

private theorem rup782 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl317 : Clause317 P) : Clause782 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl317 arg0 u0

private theorem rup783 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl341 : Clause341 P) : Clause783 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl341 arg0 u0

private theorem rup784 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl773 : Clause773 P) : Clause784 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl773 arg0 u0

private theorem rup785 (P : Nat → Prop)
    (cl777 : Clause777 P)
    (cl774 : Clause774 P) : Clause785 P := by
  intro arg0
  have u0 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl774 arg0 u0

private theorem rup786 (P : Nat → Prop)
    (cl781 : Clause781 P)
    (cl780 : Clause780 P)
    (cl777 : Clause777 P)
    (cl775 : Clause775 P) : Clause786 P := by
  intro arg0
  have u0 : ¬ P 103 := fun opp => cl781 opp
  have u1 : ¬ P 99 := fun opp => cl780 opp
  have u2 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl775 u2 u0 u1 arg0

private theorem rup787 (P : Nat → Prop)
    (cl779 : Clause779 P)
    (cl770 : Clause770 P)
    (cl759 : Clause759 P)
    (cl778 : Clause778 P)
    (cl783 : Clause783 P)
    (cl699 : Clause699 P) : Clause787 P := by
  intro arg0
  have u0 : ¬ P 207 := fun opp => cl779 opp
  have u1 : ¬ P 212 := fun opp => cl770 opp
  have u2 : ¬ P 208 := fun opp => cl759 opp
  have u3 : ¬ P 203 := fun opp => cl778 opp
  have u4 : ¬ P 211 := fun opp => cl783 opp
  exact cl699 arg0 u4 u2 u1 u3 u0

private theorem rup788 (P : Nat → Prop)
    (cl787 : Clause787 P)
    (cl242 : Clause242 P) : Clause788 P := by
  intro arg0
  have u0 : P 204 := Classical.byContradiction fun opp => cl787 opp
  exact cl242 u0 arg0

private theorem rup789 (P : Nat → Prop)
    (cl787 : Clause787 P)
    (cl777 : Clause777 P)
    (cl442 : Clause442 P) : Clause789 P := by
  intro arg0
  have u0 : P 204 := Classical.byContradiction fun opp => cl787 opp
  have u1 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl442 u0 u1 arg0

private theorem rup790 (P : Nat → Prop)
    (cl788 : Clause788 P)
    (cl750 : Clause750 P)
    (cl763 : Clause763 P)
    (cl771 : Clause771 P)
    (cl573 : Clause573 P) : Clause790 P := by
  intro arg0
  have u0 : ¬ P 224 := fun opp => cl788 opp
  have u1 : ¬ P 223 := fun opp => cl750 opp
  have u2 : ¬ P 228 := fun opp => cl763 opp
  have u3 : ¬ P 232 := fun opp => cl771 opp
  exact cl573 arg0 u0 u1 u3 u2

private theorem rup791 (P : Nat → Prop)
    (cl789 : Clause789 P)
    (cl757 : Clause757 P)
    (cl772 : Clause772 P)
    (cl561 : Clause561 P)
    (cl21 : Clause21 P) : Clause791 P := by
  intro arg0
  have u0 : ¬ P 283 := fun opp => cl789 opp
  have u1 : ¬ P 280 := fun opp => cl757 opp
  have u2 : ¬ P 282 := fun opp => cl772 opp
  have u3 : ¬ P 284 := fun opp => cl561 opp
  exact cl21 u1 arg0 u2 u0 u3

private theorem rup792 (P : Nat → Prop)
    (cl791 : Clause791 P)
    (cl247 : Clause247 P) : Clause792 P := by
  intro arg0
  have u0 : P 281 := Classical.byContradiction fun opp => cl791 opp
  exact cl247 arg0 u0

private theorem rup793 (P : Nat → Prop)
    (cl791 : Clause791 P)
    (cl345 : Clause345 P) : Clause793 P := by
  intro arg0
  have u0 : P 281 := Classical.byContradiction fun opp => cl791 opp
  exact cl345 arg0 u0

private theorem rup794 (P : Nat → Prop)
    (cl791 : Clause791 P)
    (cl777 : Clause777 P)
    (cl441 : Clause441 P) : Clause794 P := by
  intro arg0
  have u0 : P 281 := Classical.byContradiction fun opp => cl791 opp
  have u1 : P 277 := Classical.byContradiction fun opp => cl777 opp
  exact cl441 arg0 u1 u0

private theorem rup795 (P : Nat → Prop)
    (cl794 : Clause794 P)
    (cl584 : Clause584 P)
    (cl680 : Clause680 P)
    (cl583 : Clause583 P)
    (cl522 : Clause522 P) : Clause795 P := by
  intro arg0
  have u0 : ¬ P 0 := fun opp => cl794 opp
  have u1 : ¬ P 9 := fun opp => cl584 opp
  have u2 : ¬ P 6 := fun opp => cl680 opp
  have u3 : ¬ P 4 := fun opp => cl583 opp
  exact cl522 u2 u0 u3 arg0 u1

private theorem rup796 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl392 : Clause392 P) : Clause796 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl392 arg0 u0

private theorem rup797 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl395 : Clause395 P) : Clause797 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl395 u0 arg0

private theorem rup798 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl396 : Clause396 P) : Clause798 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl396 u0 arg0

private theorem rup799 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl397 : Clause397 P) : Clause799 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl397 u0 arg0

private theorem rup800 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl399 : Clause399 P) : Clause800 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl399 u0 arg0

private theorem rup801 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl400 : Clause400 P) : Clause801 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl400 u0 arg0

private theorem rup802 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl401 : Clause401 P) : Clause802 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl401 u0 arg0

private theorem rup803 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl402 : Clause402 P) : Clause803 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl402 u0 arg0

private theorem rup804 (P : Nat → Prop)
    (cl795 : Clause795 P)
    (cl673 : Clause673 P) : Clause804 P := by
  intro arg0
  have u0 : P 5 := Classical.byContradiction fun opp => cl795 opp
  exact cl673 arg0 u0

private theorem rup805 (P : Nat → Prop)
    (cl796 : Clause796 P)
    (cl794 : Clause794 P)
    (cl583 : Clause583 P)
    (cl575 : Clause575 P) : Clause805 P := by
  intro arg0
  have u0 : ¬ P 1 := fun opp => cl796 opp
  have u1 : ¬ P 0 := fun opp => cl794 opp
  have u2 : ¬ P 4 := fun opp => cl583 opp
  exact cl575 arg0 u0 u1 u2

private theorem rup806 (P : Nat → Prop)
    (cl798 : Clause798 P)
    (cl709 : Clause709 P) : Clause806 P := by
  intro arg0
  have u0 : ¬ P 15 := fun opp => cl798 opp
  exact cl709 arg0 u0

private theorem rup807 (P : Nat → Prop)
    (cl799 : Clause799 P)
    (cl798 : Clause798 P)
    (cl689 : Clause689 P)
    (cl582 : Clause582 P)
    (cl4 : Clause4 P) : Clause807 P := by
  intro arg0
  have u0 : ¬ P 16 := fun opp => cl799 opp
  have u1 : ¬ P 15 := fun opp => cl798 opp
  have u2 : ¬ P 18 := fun opp => cl689 opp
  have u3 : ¬ P 19 := fun opp => cl582 opp
  exact cl4 u1 u0 arg0 u2 u3

private theorem rup808 (P : Nat → Prop)
    (cl807 : Clause807 P)
    (cl403 : Clause403 P) : Clause808 P := by
  intro arg0
  have u0 : P 17 := Classical.byContradiction fun opp => cl807 opp
  exact cl403 u0 arg0

private theorem rup809 (P : Nat → Prop)
    (cl807 : Clause807 P)
    (cl404 : Clause404 P) : Clause809 P := by
  intro arg0
  have u0 : P 17 := Classical.byContradiction fun opp => cl807 opp
  exact cl404 u0 arg0

private theorem rup810 (P : Nat → Prop)
    (cl807 : Clause807 P)
    (cl177 : Clause177 P)
    (cl176 : Clause176 P)
    (cl767 : Clause767 P)
    (cl790 : Clause790 P)
    (cl158 : Clause158 P)
    (cl157 : Clause157 P)
    (cl768 : Clause768 P)
    (cl793 : Clause793 P)
    (cl156 : Clause156 P)
    (cl155 : Clause155 P)
    (cl138 : Clause138 P)
    (cl137 : Clause137 P)
    (cl136 : Clause136 P)
    (cl135 : Clause135 P)
    (cl134 : Clause134 P)
    (cl133 : Clause133 P)
    (cl132 : Clause132 P)
    (cl131 : Clause131 P)
    (cl281 : Clause281 P)
    (cl491 : Clause491 P)
    (cl19 : Clause19 P) : Clause810 P := by
  intro arg0
  have u0 : P 17 := Classical.byContradiction fun opp => cl807 opp
  have u1 : ¬ P 274 := fun opp => cl177 opp
  have u2 : ¬ P 273 := fun opp => cl176 opp
  have u3 : ¬ P 268 := fun opp => cl767 opp
  have u4 : ¬ P 271 := fun opp => cl790 opp
  have u5 : ¬ P 270 := fun opp => cl158 opp
  have u6 : ¬ P 269 := fun opp => cl157 opp
  have u7 : ¬ P 272 := fun opp => cl768 opp
  have u8 : ¬ P 264 := fun opp => cl793 opp
  have u9 : ¬ P 266 := fun opp => cl156 opp
  have u10 : ¬ P 265 := fun opp => cl155 opp
  have u11 : ¬ P 262 := fun opp => cl138 opp
  have u12 : ¬ P 261 := fun opp => cl137 opp
  have u13 : ¬ P 260 := fun opp => cl136 opp
  have u14 : ¬ P 259 := fun opp => cl135 opp
  have u15 : ¬ P 258 := fun opp => cl134 opp
  have u16 : ¬ P 257 := fun opp => cl133 opp
  have u17 : ¬ P 256 := fun opp => cl132 opp
  have u18 : ¬ P 255 := fun opp => cl131 opp
  have u19 : ¬ P 267 := fun opp => cl281 arg0 opp
  have u20 : ¬ P 263 := fun opp => cl491 u0 arg0 opp
  exact cl19 u18 u17 u16 u15 u14 u13 u12 u11 u20 u8 u10 u9 u19 u3 u6 u5 u4 u7 u2 u1

private theorem rup811 (P : Nat → Prop)
    (cl681 : Clause681 P)
    (cl795 : Clause795 P)
    (cl809 : Clause809 P)
    (cl761 : Clause761 P)
    (cl753 : Clause753 P)
    (cl105 : Clause105 P)
    (cl179 : Clause179 P)
    (cl696 : Clause696 P)
    (cl808 : Clause808 P)
    (cl104 : Clause104 P)
    (cl103 : Clause103 P)
    (cl170 : Clause170 P)
    (cl151 : Clause151 P)
    (cl102 : Clause102 P)
    (cl101 : Clause101 P)
    (cl100 : Clause100 P)
    (cl99 : Clause99 P)
    (cl150 : Clause150 P)
    (cl98 : Clause98 P)
    (cl336 : Clause336 P)
    (cl482 : Clause482 P)
    (cl496 : Clause496 P)
    (cl9 : Clause9 P) : Clause811 P := by
  intro arg0
  have u0 : P 11 := Classical.byContradiction fun opp => cl681 opp
  have u1 : P 5 := Classical.byContradiction fun opp => cl795 opp
  have u2 : ¬ P 89 := fun opp => cl809 opp
  have u3 : ¬ P 87 := fun opp => cl761 opp
  have u4 : ¬ P 79 := fun opp => cl753 opp
  have u5 : ¬ P 85 := fun opp => cl105 opp
  have u6 : ¬ P 84 := fun opp => cl179 opp
  have u7 : ¬ P 83 := fun opp => cl696 opp
  have u8 : ¬ P 88 := fun opp => cl808 opp
  have u9 : ¬ P 81 := fun opp => cl104 opp
  have u10 : ¬ P 80 := fun opp => cl103 opp
  have u11 : ¬ P 70 := fun opp => cl170 opp
  have u12 : ¬ P 73 := fun opp => cl151 opp
  have u13 : ¬ P 77 := fun opp => cl102 opp
  have u14 : ¬ P 76 := fun opp => cl101 opp
  have u15 : ¬ P 75 := fun opp => cl100 opp
  have u16 : ¬ P 74 := fun opp => cl99 opp
  have u17 : ¬ P 72 := fun opp => cl150 opp
  have u18 : ¬ P 71 := fun opp => cl98 opp
  have u19 : ¬ P 78 := fun opp => cl336 opp arg0
  have u20 : ¬ P 86 := fun opp => cl482 u0 opp arg0
  have u21 : ¬ P 82 := fun opp => cl496 u1 opp arg0
  exact cl9 u11 u18 u17 u12 u16 u15 u14 u13 u19 u4 u10 u9 u21 u7 u6 u5 u20 u3 u8 u2

private theorem rup812 (P : Nat → Prop)
    (cl811 : Clause811 P)
    (cl131 : Clause131 P)
    (cl132 : Clause132 P)
    (cl133 : Clause133 P)
    (cl134 : Clause134 P)
    (cl135 : Clause135 P)
    (cl136 : Clause136 P)
    (cl137 : Clause137 P)
    (cl138 : Clause138 P)
    (cl155 : Clause155 P)
    (cl156 : Clause156 P)
    (cl793 : Clause793 P)
    (cl768 : Clause768 P)
    (cl157 : Clause157 P)
    (cl158 : Clause158 P)
    (cl790 : Clause790 P)
    (cl767 : Clause767 P)
    (cl176 : Clause176 P)
    (cl177 : Clause177 P)
    (cl19 : Clause19 P) : Clause812 P := by
  intro arg0
  have u0 : ¬ P 263 := fun opp => cl811 opp
  have u1 : ¬ P 255 := fun opp => cl131 opp
  have u2 : ¬ P 256 := fun opp => cl132 opp
  have u3 : ¬ P 257 := fun opp => cl133 opp
  have u4 : ¬ P 258 := fun opp => cl134 opp
  have u5 : ¬ P 259 := fun opp => cl135 opp
  have u6 : ¬ P 260 := fun opp => cl136 opp
  have u7 : ¬ P 261 := fun opp => cl137 opp
  have u8 : ¬ P 262 := fun opp => cl138 opp
  have u9 : ¬ P 265 := fun opp => cl155 opp
  have u10 : ¬ P 266 := fun opp => cl156 opp
  have u11 : ¬ P 264 := fun opp => cl793 opp
  have u12 : ¬ P 272 := fun opp => cl768 opp
  have u13 : ¬ P 269 := fun opp => cl157 opp
  have u14 : ¬ P 270 := fun opp => cl158 opp
  have u15 : ¬ P 271 := fun opp => cl790 opp
  have u16 : ¬ P 268 := fun opp => cl767 opp
  have u17 : ¬ P 273 := fun opp => cl176 opp
  have u18 : ¬ P 274 := fun opp => cl177 opp
  exact cl19 u1 u2 u3 u4 u5 u6 u7 u8 u0 u11 u9 u10 arg0 u16 u13 u14 u15 u12 u17 u18

private theorem rup813 (P : Nat → Prop)
    (cl812 : Clause812 P)
    (cl338 : Clause338 P) : Clause813 P := by
  intro arg0
  have u0 : P 267 := Classical.byContradiction fun opp => cl812 opp
  exact cl338 arg0 u0

private theorem rup814 (P : Nat → Prop)
    (cl812 : Clause812 P)
    (cl339 : Clause339 P) : Clause814 P := by
  intro arg0
  have u0 : P 267 := Classical.byContradiction fun opp => cl812 opp
  exact cl339 arg0 u0

private theorem rup815 (P : Nat → Prop)
    (cl812 : Clause812 P)
    (cl681 : Clause681 P)
    (cl483 : Clause483 P) : Clause815 P := by
  intro arg0
  have u0 : P 267 := Classical.byContradiction fun opp => cl812 opp
  have u1 : P 11 := Classical.byContradiction fun opp => cl681 opp
  exact cl483 u1 arg0 u0

private theorem rup816 (P : Nat → Prop)
    (cl814 : Clause814 P)
    (cl813 : Clause813 P)
    (cl98 : Clause98 P)
    (cl150 : Clause150 P)
    (cl99 : Clause99 P)
    (cl100 : Clause100 P)
    (cl101 : Clause101 P)
    (cl102 : Clause102 P)
    (cl151 : Clause151 P)
    (cl170 : Clause170 P)
    (cl103 : Clause103 P)
    (cl104 : Clause104 P)
    (cl808 : Clause808 P)
    (cl696 : Clause696 P)
    (cl179 : Clause179 P)
    (cl105 : Clause105 P)
    (cl815 : Clause815 P)
    (cl753 : Clause753 P)
    (cl761 : Clause761 P)
    (cl809 : Clause809 P)
    (cl9 : Clause9 P) : Clause816 P := by
  have u0 : ¬ P 82 := fun opp => cl814 opp
  have u1 : ¬ P 78 := fun opp => cl813 opp
  have u2 : ¬ P 71 := fun opp => cl98 opp
  have u3 : ¬ P 72 := fun opp => cl150 opp
  have u4 : ¬ P 74 := fun opp => cl99 opp
  have u5 : ¬ P 75 := fun opp => cl100 opp
  have u6 : ¬ P 76 := fun opp => cl101 opp
  have u7 : ¬ P 77 := fun opp => cl102 opp
  have u8 : ¬ P 73 := fun opp => cl151 opp
  have u9 : ¬ P 70 := fun opp => cl170 opp
  have u10 : ¬ P 80 := fun opp => cl103 opp
  have u11 : ¬ P 81 := fun opp => cl104 opp
  have u12 : ¬ P 88 := fun opp => cl808 opp
  have u13 : ¬ P 83 := fun opp => cl696 opp
  have u14 : ¬ P 84 := fun opp => cl179 opp
  have u15 : ¬ P 85 := fun opp => cl105 opp
  have u16 : ¬ P 86 := fun opp => cl815 opp
  have u17 : ¬ P 79 := fun opp => cl753 opp
  have u18 : ¬ P 87 := fun opp => cl761 opp
  have u19 : ¬ P 89 := fun opp => cl809 opp
  exact cl9 u9 u2 u3 u8 u4 u5 u6 u7 u1 u17 u10 u11 u0 u13 u14 u15 u16 u18 u12 u19

theorem no_assignment (P : Nat → Prop)
    (cl1 : Clause1 P)
    (cl2 : Clause2 P)
    (cl3 : Clause3 P)
    (cl4 : Clause4 P)
    (cl5 : Clause5 P)
    (cl6 : Clause6 P)
    (cl7 : Clause7 P)
    (cl8 : Clause8 P)
    (cl9 : Clause9 P)
    (cl10 : Clause10 P)
    (cl11 : Clause11 P)
    (cl12 : Clause12 P)
    (cl13 : Clause13 P)
    (cl14 : Clause14 P)
    (cl15 : Clause15 P)
    (cl16 : Clause16 P)
    (cl17 : Clause17 P)
    (cl18 : Clause18 P)
    (cl19 : Clause19 P)
    (cl20 : Clause20 P)
    (cl21 : Clause21 P)
    (cl22 : Clause22 P)
    (cl23 : Clause23 P)
    (cl24 : Clause24 P)
    (cl25 : Clause25 P)
    (cl26 : Clause26 P)
    (cl27 : Clause27 P)
    (cl28 : Clause28 P)
    (cl29 : Clause29 P)
    (cl30 : Clause30 P)
    (cl31 : Clause31 P)
    (cl32 : Clause32 P)
    (cl33 : Clause33 P)
    (cl34 : Clause34 P)
    (cl35 : Clause35 P)
    (cl36 : Clause36 P)
    (cl37 : Clause37 P)
    (cl38 : Clause38 P)
    (cl39 : Clause39 P)
    (cl40 : Clause40 P)
    (cl41 : Clause41 P)
    (cl42 : Clause42 P)
    (cl43 : Clause43 P)
    (cl44 : Clause44 P)
    (cl45 : Clause45 P)
    (cl46 : Clause46 P)
    (cl47 : Clause47 P)
    (cl48 : Clause48 P)
    (cl49 : Clause49 P)
    (cl50 : Clause50 P)
    (cl51 : Clause51 P)
    (cl52 : Clause52 P)
    (cl53 : Clause53 P)
    (cl54 : Clause54 P)
    (cl55 : Clause55 P)
    (cl56 : Clause56 P)
    (cl57 : Clause57 P)
    (cl58 : Clause58 P)
    (cl59 : Clause59 P)
    (cl60 : Clause60 P)
    (cl61 : Clause61 P)
    (cl62 : Clause62 P)
    (cl63 : Clause63 P)
    (cl64 : Clause64 P)
    (cl65 : Clause65 P)
    (cl66 : Clause66 P)
    (cl67 : Clause67 P)
    (cl68 : Clause68 P)
    (cl69 : Clause69 P)
    (cl70 : Clause70 P)
    (cl71 : Clause71 P)
    (cl72 : Clause72 P)
    (cl73 : Clause73 P)
    (cl74 : Clause74 P)
    (cl75 : Clause75 P)
    (cl76 : Clause76 P)
    (cl77 : Clause77 P)
    (cl78 : Clause78 P)
    (cl79 : Clause79 P)
    (cl80 : Clause80 P)
    (cl81 : Clause81 P)
    (cl82 : Clause82 P)
    (cl83 : Clause83 P)
    (cl84 : Clause84 P)
    (cl85 : Clause85 P)
    (cl86 : Clause86 P)
    (cl87 : Clause87 P)
    (cl88 : Clause88 P)
    (cl89 : Clause89 P)
    (cl90 : Clause90 P)
    (cl91 : Clause91 P)
    (cl92 : Clause92 P)
    (cl93 : Clause93 P)
    (cl94 : Clause94 P)
    (cl95 : Clause95 P)
    (cl96 : Clause96 P)
    (cl97 : Clause97 P)
    (cl98 : Clause98 P)
    (cl99 : Clause99 P)
    (cl100 : Clause100 P)
    (cl101 : Clause101 P)
    (cl102 : Clause102 P)
    (cl103 : Clause103 P)
    (cl104 : Clause104 P)
    (cl105 : Clause105 P)
    (cl106 : Clause106 P)
    (cl107 : Clause107 P)
    (cl108 : Clause108 P)
    (cl109 : Clause109 P)
    (cl110 : Clause110 P)
    (cl111 : Clause111 P)
    (cl112 : Clause112 P)
    (cl113 : Clause113 P)
    (cl114 : Clause114 P)
    (cl115 : Clause115 P)
    (cl116 : Clause116 P)
    (cl117 : Clause117 P)
    (cl118 : Clause118 P)
    (cl119 : Clause119 P)
    (cl120 : Clause120 P)
    (cl121 : Clause121 P)
    (cl122 : Clause122 P)
    (cl123 : Clause123 P)
    (cl124 : Clause124 P)
    (cl125 : Clause125 P)
    (cl126 : Clause126 P)
    (cl127 : Clause127 P)
    (cl128 : Clause128 P)
    (cl129 : Clause129 P)
    (cl130 : Clause130 P)
    (cl131 : Clause131 P)
    (cl132 : Clause132 P)
    (cl133 : Clause133 P)
    (cl134 : Clause134 P)
    (cl135 : Clause135 P)
    (cl136 : Clause136 P)
    (cl137 : Clause137 P)
    (cl138 : Clause138 P)
    (cl139 : Clause139 P)
    (cl140 : Clause140 P)
    (cl141 : Clause141 P)
    (cl142 : Clause142 P)
    (cl143 : Clause143 P)
    (cl144 : Clause144 P)
    (cl145 : Clause145 P)
    (cl146 : Clause146 P)
    (cl147 : Clause147 P)
    (cl148 : Clause148 P)
    (cl149 : Clause149 P)
    (cl150 : Clause150 P)
    (cl151 : Clause151 P)
    (cl152 : Clause152 P)
    (cl153 : Clause153 P)
    (cl154 : Clause154 P)
    (cl155 : Clause155 P)
    (cl156 : Clause156 P)
    (cl157 : Clause157 P)
    (cl158 : Clause158 P)
    (cl159 : Clause159 P)
    (cl160 : Clause160 P)
    (cl161 : Clause161 P)
    (cl162 : Clause162 P)
    (cl163 : Clause163 P)
    (cl164 : Clause164 P)
    (cl165 : Clause165 P)
    (cl166 : Clause166 P)
    (cl167 : Clause167 P)
    (cl168 : Clause168 P)
    (cl169 : Clause169 P)
    (cl170 : Clause170 P)
    (cl171 : Clause171 P)
    (cl172 : Clause172 P)
    (cl173 : Clause173 P)
    (cl174 : Clause174 P)
    (cl175 : Clause175 P)
    (cl176 : Clause176 P)
    (cl177 : Clause177 P)
    (cl178 : Clause178 P)
    (cl179 : Clause179 P)
    (cl180 : Clause180 P)
    (cl181 : Clause181 P)
    (cl182 : Clause182 P)
    (cl183 : Clause183 P)
    (cl184 : Clause184 P)
    (cl185 : Clause185 P)
    (cl186 : Clause186 P)
    (cl187 : Clause187 P)
    (cl188 : Clause188 P)
    (cl189 : Clause189 P)
    (cl190 : Clause190 P)
    (cl191 : Clause191 P)
    (cl192 : Clause192 P)
    (cl193 : Clause193 P)
    (cl194 : Clause194 P)
    (cl195 : Clause195 P)
    (cl196 : Clause196 P)
    (cl197 : Clause197 P)
    (cl198 : Clause198 P)
    (cl199 : Clause199 P)
    (cl200 : Clause200 P)
    (cl201 : Clause201 P)
    (cl202 : Clause202 P)
    (cl203 : Clause203 P)
    (cl204 : Clause204 P)
    (cl205 : Clause205 P)
    (cl206 : Clause206 P)
    (cl207 : Clause207 P)
    (cl208 : Clause208 P)
    (cl209 : Clause209 P)
    (cl210 : Clause210 P)
    (cl211 : Clause211 P)
    (cl212 : Clause212 P)
    (cl213 : Clause213 P)
    (cl214 : Clause214 P)
    (cl215 : Clause215 P)
    (cl216 : Clause216 P)
    (cl217 : Clause217 P)
    (cl218 : Clause218 P)
    (cl219 : Clause219 P)
    (cl220 : Clause220 P)
    (cl221 : Clause221 P)
    (cl222 : Clause222 P)
    (cl223 : Clause223 P)
    (cl224 : Clause224 P)
    (cl225 : Clause225 P)
    (cl226 : Clause226 P)
    (cl227 : Clause227 P)
    (cl228 : Clause228 P)
    (cl229 : Clause229 P)
    (cl230 : Clause230 P)
    (cl231 : Clause231 P)
    (cl232 : Clause232 P)
    (cl233 : Clause233 P)
    (cl234 : Clause234 P)
    (cl235 : Clause235 P)
    (cl236 : Clause236 P)
    (cl237 : Clause237 P)
    (cl238 : Clause238 P)
    (cl239 : Clause239 P)
    (cl240 : Clause240 P)
    (cl241 : Clause241 P)
    (cl242 : Clause242 P)
    (cl243 : Clause243 P)
    (cl244 : Clause244 P)
    (cl245 : Clause245 P)
    (cl246 : Clause246 P)
    (cl247 : Clause247 P)
    (cl248 : Clause248 P)
    (cl249 : Clause249 P)
    (cl250 : Clause250 P)
    (cl251 : Clause251 P)
    (cl252 : Clause252 P)
    (cl253 : Clause253 P)
    (cl254 : Clause254 P)
    (cl255 : Clause255 P)
    (cl256 : Clause256 P)
    (cl257 : Clause257 P)
    (cl258 : Clause258 P)
    (cl259 : Clause259 P)
    (cl260 : Clause260 P)
    (cl261 : Clause261 P)
    (cl262 : Clause262 P)
    (cl263 : Clause263 P)
    (cl264 : Clause264 P)
    (cl265 : Clause265 P)
    (cl266 : Clause266 P)
    (cl267 : Clause267 P)
    (cl268 : Clause268 P)
    (cl269 : Clause269 P)
    (cl270 : Clause270 P)
    (cl271 : Clause271 P)
    (cl272 : Clause272 P)
    (cl273 : Clause273 P)
    (cl274 : Clause274 P)
    (cl275 : Clause275 P)
    (cl276 : Clause276 P)
    (cl277 : Clause277 P)
    (cl278 : Clause278 P)
    (cl279 : Clause279 P)
    (cl280 : Clause280 P)
    (cl281 : Clause281 P)
    (cl282 : Clause282 P)
    (cl283 : Clause283 P)
    (cl284 : Clause284 P)
    (cl285 : Clause285 P)
    (cl286 : Clause286 P)
    (cl287 : Clause287 P)
    (cl288 : Clause288 P)
    (cl289 : Clause289 P)
    (cl290 : Clause290 P)
    (cl291 : Clause291 P)
    (cl292 : Clause292 P)
    (cl293 : Clause293 P)
    (cl294 : Clause294 P)
    (cl295 : Clause295 P)
    (cl296 : Clause296 P)
    (cl297 : Clause297 P)
    (cl298 : Clause298 P)
    (cl299 : Clause299 P)
    (cl300 : Clause300 P)
    (cl301 : Clause301 P)
    (cl302 : Clause302 P)
    (cl303 : Clause303 P)
    (cl304 : Clause304 P)
    (cl305 : Clause305 P)
    (cl306 : Clause306 P)
    (cl307 : Clause307 P)
    (cl308 : Clause308 P)
    (cl309 : Clause309 P)
    (cl310 : Clause310 P)
    (cl311 : Clause311 P)
    (cl312 : Clause312 P)
    (cl313 : Clause313 P)
    (cl314 : Clause314 P)
    (cl315 : Clause315 P)
    (cl316 : Clause316 P)
    (cl317 : Clause317 P)
    (cl318 : Clause318 P)
    (cl319 : Clause319 P)
    (cl320 : Clause320 P)
    (cl321 : Clause321 P)
    (cl322 : Clause322 P)
    (cl323 : Clause323 P)
    (cl324 : Clause324 P)
    (cl325 : Clause325 P)
    (cl326 : Clause326 P)
    (cl327 : Clause327 P)
    (cl328 : Clause328 P)
    (cl329 : Clause329 P)
    (cl330 : Clause330 P)
    (cl331 : Clause331 P)
    (cl332 : Clause332 P)
    (cl333 : Clause333 P)
    (cl334 : Clause334 P)
    (cl335 : Clause335 P)
    (cl336 : Clause336 P)
    (cl337 : Clause337 P)
    (cl338 : Clause338 P)
    (cl339 : Clause339 P)
    (cl340 : Clause340 P)
    (cl341 : Clause341 P)
    (cl342 : Clause342 P)
    (cl343 : Clause343 P)
    (cl344 : Clause344 P)
    (cl345 : Clause345 P)
    (cl346 : Clause346 P)
    (cl347 : Clause347 P)
    (cl348 : Clause348 P)
    (cl349 : Clause349 P)
    (cl350 : Clause350 P)
    (cl351 : Clause351 P)
    (cl352 : Clause352 P)
    (cl353 : Clause353 P)
    (cl354 : Clause354 P)
    (cl355 : Clause355 P)
    (cl356 : Clause356 P)
    (cl357 : Clause357 P)
    (cl358 : Clause358 P)
    (cl359 : Clause359 P)
    (cl360 : Clause360 P)
    (cl361 : Clause361 P)
    (cl362 : Clause362 P)
    (cl363 : Clause363 P)
    (cl364 : Clause364 P)
    (cl365 : Clause365 P)
    (cl366 : Clause366 P)
    (cl367 : Clause367 P)
    (cl368 : Clause368 P)
    (cl369 : Clause369 P)
    (cl370 : Clause370 P)
    (cl371 : Clause371 P)
    (cl372 : Clause372 P)
    (cl373 : Clause373 P)
    (cl374 : Clause374 P)
    (cl375 : Clause375 P)
    (cl376 : Clause376 P)
    (cl377 : Clause377 P)
    (cl378 : Clause378 P)
    (cl379 : Clause379 P)
    (cl380 : Clause380 P)
    (cl381 : Clause381 P)
    (cl382 : Clause382 P)
    (cl383 : Clause383 P)
    (cl384 : Clause384 P)
    (cl385 : Clause385 P)
    (cl386 : Clause386 P)
    (cl387 : Clause387 P)
    (cl388 : Clause388 P)
    (cl389 : Clause389 P)
    (cl390 : Clause390 P)
    (cl391 : Clause391 P)
    (cl392 : Clause392 P)
    (cl393 : Clause393 P)
    (cl394 : Clause394 P)
    (cl395 : Clause395 P)
    (cl396 : Clause396 P)
    (cl397 : Clause397 P)
    (cl398 : Clause398 P)
    (cl399 : Clause399 P)
    (cl400 : Clause400 P)
    (cl401 : Clause401 P)
    (cl402 : Clause402 P)
    (cl403 : Clause403 P)
    (cl404 : Clause404 P)
    (cl405 : Clause405 P)
    (cl406 : Clause406 P)
    (cl407 : Clause407 P)
    (cl408 : Clause408 P)
    (cl409 : Clause409 P)
    (cl410 : Clause410 P)
    (cl411 : Clause411 P)
    (cl412 : Clause412 P)
    (cl413 : Clause413 P)
    (cl414 : Clause414 P)
    (cl415 : Clause415 P)
    (cl416 : Clause416 P)
    (cl417 : Clause417 P)
    (cl418 : Clause418 P)
    (cl419 : Clause419 P)
    (cl420 : Clause420 P)
    (cl421 : Clause421 P)
    (cl422 : Clause422 P)
    (cl423 : Clause423 P)
    (cl424 : Clause424 P)
    (cl425 : Clause425 P)
    (cl426 : Clause426 P)
    (cl427 : Clause427 P)
    (cl428 : Clause428 P)
    (cl429 : Clause429 P)
    (cl430 : Clause430 P)
    (cl431 : Clause431 P)
    (cl432 : Clause432 P)
    (cl433 : Clause433 P)
    (cl434 : Clause434 P)
    (cl435 : Clause435 P)
    (cl436 : Clause436 P)
    (cl437 : Clause437 P)
    (cl438 : Clause438 P)
    (cl439 : Clause439 P)
    (cl440 : Clause440 P)
    (cl441 : Clause441 P)
    (cl442 : Clause442 P)
    (cl443 : Clause443 P)
    (cl444 : Clause444 P)
    (cl445 : Clause445 P)
    (cl446 : Clause446 P)
    (cl447 : Clause447 P)
    (cl448 : Clause448 P)
    (cl449 : Clause449 P)
    (cl450 : Clause450 P)
    (cl451 : Clause451 P)
    (cl452 : Clause452 P)
    (cl453 : Clause453 P)
    (cl454 : Clause454 P)
    (cl455 : Clause455 P)
    (cl456 : Clause456 P)
    (cl457 : Clause457 P)
    (cl458 : Clause458 P)
    (cl459 : Clause459 P)
    (cl460 : Clause460 P)
    (cl461 : Clause461 P)
    (cl462 : Clause462 P)
    (cl463 : Clause463 P)
    (cl464 : Clause464 P)
    (cl465 : Clause465 P)
    (cl466 : Clause466 P)
    (cl467 : Clause467 P)
    (cl468 : Clause468 P)
    (cl469 : Clause469 P)
    (cl470 : Clause470 P)
    (cl471 : Clause471 P)
    (cl472 : Clause472 P)
    (cl473 : Clause473 P)
    (cl474 : Clause474 P)
    (cl475 : Clause475 P)
    (cl476 : Clause476 P)
    (cl477 : Clause477 P)
    (cl478 : Clause478 P)
    (cl479 : Clause479 P)
    (cl480 : Clause480 P)
    (cl481 : Clause481 P)
    (cl482 : Clause482 P)
    (cl483 : Clause483 P)
    (cl484 : Clause484 P)
    (cl485 : Clause485 P)
    (cl486 : Clause486 P)
    (cl487 : Clause487 P)
    (cl488 : Clause488 P)
    (cl489 : Clause489 P)
    (cl490 : Clause490 P)
    (cl491 : Clause491 P)
    (cl492 : Clause492 P)
    (cl493 : Clause493 P)
    (cl494 : Clause494 P)
    (cl495 : Clause495 P)
    (cl496 : Clause496 P)
    (cl497 : Clause497 P)
    (cl498 : Clause498 P)
    (cl499 : Clause499 P)
    (cl500 : Clause500 P)
    (cl501 : Clause501 P)
    (cl502 : Clause502 P)
    (cl503 : Clause503 P)
    (cl504 : Clause504 P)
    (cl505 : Clause505 P)
    (cl506 : Clause506 P)
    (cl507 : Clause507 P)
    (cl508 : Clause508 P)
    (cl509 : Clause509 P)
    (cl510 : Clause510 P)
    : False := by
  have cl511 := rup511 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl352 cl255 cl219 cl358 cl11
  have cl512 := rup512 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl406 cl359 cl235 cl223 cl478 cl481 cl7 cl8 cl254
  have cl513 := rup513 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl406 cl359 cl235 cl246 cl258 cl260 cl7 cl8 cl254
  have cl514 := rup514 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl406 cl359 cl235 cl230 cl231 cl8
  have cl515 := rup515 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl352 cl255 cl223 cl408 cl11
  have cl516 := rup516 P cl184 cl384 cl2
  have cl517 := rup517 P cl183 cl428 cl3
  have cl518 := rup518 P cl402 cl221 cl364 cl362 cl185 cl387 cl375 cl228 cl404 cl516 cl517 cl2 cl394 cl430 cl434 cl1 cl435 cl436 cl439 cl5 cl4 cl398 cl427 cl422 cl423 cl424 cl6
  have cl519 := rup519 P cl364 cl362 cl435 cl436 cl439 cl440 cl5 cl4 cl398 cl427 cl422 cl423 cl424 cl6
  have cl520 := rup520 P cl393 cl394 cl2
  have cl521 := rup521 P cl429 cl430 cl2
  have cl522 := rup522 P cl520 cl521 cl1 cl433 cl434 cl2
  have cl523 := rup523 P cl517 cl182
  have cl524 := rup524 P cl184 cl523
  have cl525 := rup525 P cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl241 cl237 cl236 cl239 cl240 cl12
  have cl526 := rup526 P cl380 cl383 cl2
  have cl527 := rup527 P cl185 cl524 cl387 cl375 cl221 cl402 cl519 cl522 cl181 cl526 cl3 cl381 cl516
  have cl528 := rup528 P cl387 cl375 cl381 cl426 cl432 cl516 cl180 cl392 cl396 cl1 cl519
  have cl529 := rup529 P cl185 cl180 cl392 cl395 cl396 cl3 cl519 cl425 cl431 cl1
  have cl530 := rup530 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl302 cl199 cl352 cl255 cl406 cl405 cl387 cl375 cl360 cl359 cl323 cl268 cl245 cl244 cl243 cl235 cl247 cl274 cl301 cl15 cl20 cl192 cl335 cl413 cl340 cl513 cl514 cl515 cl7 cl185 cl254 cl256 cl362 cl364 cl8 cl11 cl257 cl238 cl277 cl455 cl17 cl289 cl524 cl525 cl528 cl529 cl526 cl3 cl181 cl522 cl435 cl436 cl519 cl5 cl194
  have cl531 := rup531 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl352 cl255 cl406 cl405 cl387 cl375 cl359 cl245 cl244 cl243 cl235 cl185 cl214 cl254 cl256 cl362 cl364 cl524 cl8 cl526 cl257 cl258 cl11 cl238 cl277 cl455 cl17 cl289 cl525 cl3 cl181 cl522 cl435 cl436 cl519 cl5 cl194
  have cl532 := rup532 P cl435 cl436 cl437 cl438 cl439 cl440 cl5 cl194 cl398 cl427 cl4 cl422 cl423 cl424 cl6
  have cl533 := rup533 P cl302 cl199 cl360 cl323 cl268 cl365 cl413 cl20 cl15 cl196
  have cl534 := rup534 P cl302 cl199 cl360 cl323 cl268 cl335 cl366 cl15 cl20 cl196
  have cl535 := rup535 P cl360 cl268 cl196 cl197 cl20
  have cl536 := rup536 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl193 cl188 cl189 cl269 cl410 cl7
  have cl537 := rup537 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl199 cl535 cl302 cl323 cl188 cl193 cl536 cl533 cl534 cl15 cl7 cl192
  have cl538 := rup538 P cl342 cl195 cl422 cl423 cl424 cl6 cl398 cl370 cl371 cl372 cl5
  have cl539 := rup539 P cl260 cl515
  have cl540 := rup540 P cl269 cl533
  have cl541 := rup541 P cl410 cl534
  have cl542 := rup542 P cl189 cl192 cl15
  have cl543 := rup543 P cl360 cl268 cl514 cl340 cl463 cl20
  have cl544 := rup544 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl245 cl539 cl352 cl255 cl406 cl405 cl375 cl359 cl323 cl244 cl243 cl235 cl199 cl302 cl535 cl540 cl541 cl542 cl543 cl7 cl214 cl254 cl256 cl513 cl8 cl11 cl257 cl238 cl277 cl455 cl17 cl289 cl528 cl531 cl525 cl529
  have cl545 := rup545 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl352 cl255 cl406 cl405 cl375 cl359 cl245 cl244 cl243 cl235 cl214 cl254 cl256 cl528 cl531 cl8 cl529 cl257 cl258 cl11 cl238 cl277 cl455 cl525 cl17 cl289
  have cl546 := rup546 P cl323 cl207 cl300 cl413 cl535 cl15
  have cl547 := rup547 P cl323 cl187 cl222 cl335 cl535 cl15
  have cl548 := rup548 P cl323 cl224 cl420 cl542 cl535
  have cl549 := rup549 P cl269 cl546
  have cl550 := rup550 P cl410 cl547
  have cl551 := rup551 P cl172 cl171 cl168 cl167 cl83 cl82 cl81 cl80 cl79 cl78 cl77 cl76 cl399 cl400 cl16
  have cl552 := rup552 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl172 cl171 cl168 cl167 cl83 cl82 cl81 cl80 cl79 cl78 cl77 cl76 cl550 cl549 cl548 cl375 cl532 cl387 cl245 cl206 cl255 cl352 cl353 cl418 cl539 cl545 cl7 cl193 cl246 cl514 cl543 cl524 cl348 cl442 cl11 cl203 cl446 cl551 cl522 cl204 cl205 cl16
  have cl553 := rup553 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl172 cl171 cl168 cl167 cl83 cl82 cl81 cl80 cl79 cl78 cl77 cl76 cl277 cl223 cl203 cl341 cl202 cl201 cl550 cl549 cl548 cl375 cl532 cl405 cl387 cl244 cl243 cl214 cl446 cl467 cl7 cl17 cl193 cl242 cl524 cl551 cl522 cl204 cl205 cl16
  have cl554 := rup554 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl550 cl549 cl548 cl375 cl532 cl406 cl405 cl387 cl359 cl244 cl243 cl235 cl223 cl238 cl277 cl553 cl514 cl7 cl185 cl254 cl528 cl455 cl524 cl8 cl17 cl257 cl289 cl525 cl529 cl526 cl522 cl3 cl181
  have cl555 := rup555 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl554 cl421 cl200 cl550 cl549 cl548 cl245 cl514 cl513 cl11 cl256 cl408 cl7
  have cl556 := rup556 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl550 cl549 cl548 cl245 cl200 cl421 cl554 cl555 cl214 cl348 cl11 cl246 cl260 cl7
  have cl557 := rup557 P cl556 cl535 cl323 cl186 cl329 cl411 cl15
  have cl558 := rup558 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl556 cl543 cl550 cl549 cl548 cl256 cl408 cl7
  have cl559 := rup559 P cl556 cl535 cl323 cl190 cl270 cl415 cl15
  have cl560 := rup560 P cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl556 cl543 cl550 cl549 cl548 cl260 cl513 cl7 cl214
  have cl561 := rup561 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl75 cl74 cl59 cl58 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl235 cl243 cl244 cl245 cl359 cl375 cl387 cl405 cl406 cl532 cl548 cl549 cl550 cl556 cl543 cl557 cl558 cl559 cl560 cl11 cl223 cl238 cl277 cl7 cl185 cl214 cl254 cl528 cl455 cl524 cl8 cl17 cl257 cl289 cl525 cl529 cl526 cl522 cl3 cl181
  have cl562 := rup562 P cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl239 cl240 cl12
  have cl563 := rup563 P cl381 cl516
  have cl564 := rup564 P cl561 cl285 cl301 cl21
  have cl565 := rup565 P cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl105 cl179 cl104 cl103 cl170 cl151 cl102 cl101 cl100 cl99 cl150 cl98 cl213 cl211 cl280 cl281 cl338 cl339 cl453 cl483 cl10 cl9 cl319
  have cl566 := rup566 P cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl105 cl179 cl104 cl103 cl170 cl151 cl102 cl101 cl100 cl99 cl150 cl98 cl336 cl331 cl279 cl364 cl362 cl213 cl211 cl297 cl293 cl226 cl194 cl5 cl450 cl480 cl10 cl13 cl319 cl307 cl9
  have cl567 := rup567 P cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl226 cl308 cl565 cl538 cl295 cl294 cl195 cl481 cl484 cl264 cl276 cl19 cl451 cl482 cl566 cl4 cl373 cl374 cl376 cl378 cl564 cl20
  have cl568 := rup568 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl96 cl97 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl214 cl328 cl327 cl254 cl414 cl8 cl481 cl484 cl308 cl257 cl416 cl333 cl330 cl185 cl524 cl455 cl277 cl238 cl226 cl526 cl563 cl3 cl195 cl294 cl295 cl382 cl495 cl538 cl562 cl2 cl289 cl332 cl452 cl227 cl228 cl368 cl369 cl565 cl567 cl17 cl265 cl282 cl19 cl451 cl482 cl566 cl4 cl373 cl374 cl376 cl378 cl564 cl20
  have cl569 := rup569 P cl385 cl386 cl388 cl390 cl391 cl564 cl20
  have cl570 := rup570 P cl373 cl374 cl376 cl378 cl379 cl564 cl20
  have cl571 := rup571 P cl570 cl532 cl569 cl181 cl395 cl522
  have cl572 := rup572 P cl105 cl179 cl104 cl103 cl170 cl151 cl102 cl101 cl100 cl99 cl150 cl98 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl404 cl403 cl213 cl211 cl279 cl336 cl496 cl491 cl9 cl10 cl319
  have cl573 := rup573 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl276 cl282 cl17
  have cl574 := rup574 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl96 cl97 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl569 cl185 cl524 cl571 cl568 cl397 cl396 cl570 cl214 cl328 cl327 cl254 cl414 cl8 cl481 cl484 cl308 cl257 cl416 cl333 cl330 cl455 cl277 cl238 cl226 cl495 cl538 cl562 cl4 cl289 cl403 cl404 cl565 cl573 cl19 cl482 cl572 cl451
  have cl575 := rup575 P cl426 cl432 cl1
  have cl576 := rup576 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl96 cl97 cl214 cl328 cl327 cl254 cl414 cl8 cl257 cl416 cl333 cl330 cl185 cl524 cl238 cl569 cl570 cl532 cl571 cl568 cl180 cl392 cl575 cl529 cl562 cl574 cl452
  have cl577 := rup577 P cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl538 cl396 cl397 cl4 cl403 cl404 cl565 cl19 cl451 cl482 cl572
  have cl578 := rup578 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl96 cl97 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl576 cl389 cl377 cl209 cl214 cl328 cl327 cl254 cl414 cl8 cl481 cl484 cl308 cl257 cl416 cl333 cl330 cl185 cl524 cl455 cl213 cl211 cl277 cl238 cl226 cl382 cl495 cl538 cl562 cl289 cl452 cl573 cl577 cl2 cl227 cl228 cl368 cl369 cl565 cl4 cl19 cl450 cl279 cl451 cl10
  have cl579 := rup579 P cl524 cl526 cl563 cl522 cl3 cl181
  have cl580 := rup580 P cl185 cl576 cl377 cl389 cl532 cl578 cl579 cl180 cl392 cl529 cl575
  have cl581 := rup581 P cl392 cl180 cl532 cl529 cl575
  have cl582 := rup582 P cl377 cl570
  have cl583 := rup583 P cl582 cl532
  have cl584 := rup584 P cl389 cl569
  have cl585 := rup585 P cl582 cl584 cl583 cl185 cl581 cl579
  have cl586 := rup586 P cl582 cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl585 cl195 cl362 cl364 cl368 cl538 cl369 cl4 cl194 cl5 cl228 cl227 cl295 cl294 cl254 cl214 cl297 cl293 cl331 cl451 cl482 cl465 cl480 cl566 cl13 cl308 cl292 cl298 cl8
  have cl587 := rup587 P cl561 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl247 cl198 cl197 cl196 cl254 cl214 cl318 cl484 cl21 cl407 cl20 cl249 cl251 cl252 cl8
  have cl588 := rup588 P cl561 cl247 cl198 cl248 cl407 cl21
  have cl589 := rup589 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl585 cl240 cl239 cl254 cl214 cl238 cl465 cl586 cl332 cl8 cl12 cl257
  have cl590 := rup590 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl585 cl240 cl239 cl455 cl254 cl214 cl277 cl238 cl249 cl250 cl251 cl263 cl264 cl265 cl448 cl489 cl17 cl252 cl289 cl8 cl12 cl257
  have cl591 := rup591 P cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl221 cl220 cl585 cl295 cl294 cl354 cl297 cl293 cl219 cl468 cl500 cl18 cl305 cl315 cl13
  have cl592 := rup592 P cl471 cl588 cl15
  have cl593 := rup593 P cl197 cl316 cl15
  have cl594 := rup594 P cl309 cl344 cl497 cl591
  have cl595 := rup595 P cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl213 cl211 cl286 cl287 cl288 cl10
  have cl596 := rup596 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl221 cl220 cl354 cl277 cl219 cl283 cl409 cl419 cl17 cl271 cl273 cl18
  have cl597 := rup597 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl273 cl314 cl17
  have cl598 := rup598 P cl582 cl118 cl119 cl120 cl121 cl122 cl127 cl128 cl164 cl152 cl153 cl131 cl132 cl133 cl134 cl135 cl136 cl137 cl138 cl155 cl156 cl157 cl158 cl176 cl177 cl76 cl77 cl78 cl79 cl80 cl81 cl82 cl83 cl167 cl168 cl583 cl561 cl171 cl172 cl154 cl173 cl174 cl175 cl98 cl150 cl99 cl100 cl101 cl102 cl151 cl170 cl103 cl104 cl139 cl140 cl141 cl148 cl142 cl143 cl149 cl178 cl144 cl145 cl146 cl147 cl179 cl105 cl584 cl73 cl72 cl71 cl70 cl69 cl68 cl67 cl66 cl65 cl64 cl63 cl62 cl61 cl60 cl185 cl524 cl585 cl382 cl2 cl228 cl227 cl226 cl469 cl308 cl297 cl347 cl295 cl294 cl293 cl468 cl303 cl13 cl306 cl307 cl9 cl346 cl455 cl284 cl277 cl301 cl285 cl302 cl21 cl418 cl206 cl353 cl203 cl522 cl204 cl205 cl481 cl565 cl484 cl586 cl470 cl595 cl19 cl472 cl16 cl242 cl271 cl17 cl367 cl311 cl312 cl195 cl362 cl364 cl368 cl538 cl369 cl4 cl194 cl5 cl343 cl342 cl310 cl14 cl502 cl508 cl505 cl6
  have cl599 := rup599 P cl583 cl131 cl132 cl133 cl134 cl135 cl136 cl137 cl138 cl155 cl156 cl157 cl158 cl176 cl177 cl561 cl44 cl45 cl46 cl47 cl48 cl49 cl50 cl51 cl52 cl53 cl98 cl150 cl99 cl100 cl101 cl102 cl151 cl170 cl103 cl104 cl179 cl105 cl584 cl54 cl55 cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl139 cl140 cl141 cl148 cl142 cl143 cl149 cl178 cl144 cl145 cl146 cl147 cl96 cl97 cl56 cl57 cl73 cl72 cl71 cl70 cl69 cl68 cl67 cl66 cl65 cl64 cl63 cl62 cl61 cl60 cl213 cl214 cl297 cl303 cl585 cl295 cl294 cl293 cl347 cl468 cl13 cl298 cl443 cl254 cl292 cl8 cl470 cl211 cl185 cl524 cl382 cl396 cl2 cl228 cl469 cl226 cl307 cl308 cl306 cl227 cl9 cl313 cl301 cl285 cl481 cl565 cl484 cl276 cl586 cl19 cl275 cl21 cl449 cl580 cl196 cl322 cl15 cl598 cl10 cl312 cl311 cl522 cl195 cl362 cl364 cl194 cl5 cl346 cl367 cl503 cl504 cl14
  have cl600 := rup600 P cl583 cl131 cl132 cl133 cl134 cl135 cl136 cl137 cl138 cl155 cl156 cl157 cl158 cl176 cl177 cl561 cl44 cl45 cl46 cl47 cl48 cl49 cl50 cl51 cl52 cl53 cl98 cl150 cl99 cl100 cl101 cl102 cl151 cl170 cl103 cl104 cl179 cl105 cl584 cl54 cl55 cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl139 cl140 cl141 cl148 cl142 cl143 cl149 cl178 cl144 cl145 cl146 cl147 cl96 cl97 cl56 cl57 cl73 cl72 cl71 cl70 cl69 cl68 cl67 cl66 cl65 cl64 cl63 cl62 cl61 cl60 cl213 cl214 cl297 cl303 cl585 cl295 cl294 cl293 cl347 cl468 cl13 cl298 cl443 cl254 cl292 cl8 cl470 cl211 cl185 cl524 cl382 cl396 cl2 cl228 cl469 cl226 cl307 cl308 cl306 cl227 cl9 cl313 cl301 cl285 cl481 cl565 cl484 cl276 cl586 cl19 cl275 cl21 cl449 cl580 cl196 cl322 cl15 cl598 cl10 cl312 cl311 cl522 cl195 cl362 cl364 cl194 cl5 cl346 cl367 cl506 cl507 cl14
  have cl601 := rup601 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl89 cl90 cl139 cl140 cl141 cl148 cl142 cl143 cl149 cl178 cl144 cl145 cl146 cl147 cl96 cl97 cl583 cl584 cl105 cl179 cl104 cl103 cl170 cl151 cl102 cl101 cl100 cl99 cl150 cl98 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl561 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl73 cl72 cl71 cl70 cl69 cl68 cl67 cl66 cl65 cl64 cl63 cl62 cl61 cl60 cl214 cl297 cl303 cl585 cl295 cl294 cl293 cl347 cl468 cl13 cl298 cl443 cl254 cl292 cl8 cl470 cl469 cl481 cl484 cl308 cl346 cl307 cl306 cl301 cl285 cl196 cl276 cl367 cl382 cl342 cl195 cl185 cl524 cl580 cl364 cl362 cl213 cl211 cl226 cl194 cl396 cl5 cl522 cl2 cl343 cl227 cl228 cl586 cl9 cl565 cl19 cl313 cl275 cl311 cl21 cl312 cl322 cl449 cl15 cl598 cl10 cl599 cl600 cl6 cl509 cl510 cl14
  have cl602 := rup602 P cl584 cl585 cl382 cl185 cl524 cl368 cl397 cl2
  have cl603 := rup603 P cl248 cl322 cl449 cl442 cl20 cl593
  have cl604 := rup604 P cl592 cl593 cl20 cl317 cl445 cl15
  have cl605 := rup605 P cl324 cl325 cl479 cl20
  have cl606 := rup606 P cl583 cl584 cl561 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl185 cl524 cl585 cl382 cl396 cl2 cl522 cl590 cl605 cl228 cl227 cl580 cl213 cl211 cl226 cl308 cl484 cl481 cl565 cl604 cl274 cl278 cl454 cl20 cl199 cl209 cl21 cl498 cl19 cl279 cl451 cl450 cl10
  have cl607 := rup607 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl208 cl215 cl8
  have cl608 := rup608 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl212 cl320 cl8
  have cl609 := rup609 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl210 cl216 cl8
  have cl610 := rup610 P cl278 cl454 cl20
  have cl611 := rup611 P cl610 cl592 cl593 cl20
  have cl612 := rup612 P cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl213 cl211 cl607 cl608 cl609 cl10
  have cl613 := rup613 P cl584 cl583 cl185 cl524 cl396 cl522 cl590 cl585 cl382 cl2 cl580 cl605 cl611 cl209 cl595 cl612 cl606 cl604 cl449
  have cl614 := rup614 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl356 cl270 cl186 cl199 cl459 cl564 cl11 cl449
  have cl615 := rup615 P cl582 cl584 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl226 cl585 cl382 cl185 cl524 cl308 cl484 cl481 cl577 cl2 cl227 cl228 cl586 cl565 cl19
  have cl616 := rup616 P cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl220 cl221 cl18
  have cl617 := rup617 P cl582 cl584 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl595 cl585 cl538 cl382 cl185 cl524 cl602 cl219 cl354 cl468 cl500 cl449 cl564 cl275 cl615 cl612 cl218 cl443 cl444 cl616 cl4 cl369 cl2 cl401 cl402 cl18
  have cl618 := rup618 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl256 cl186 cl270 cl356 cl617 cl11 cl458 cl457 cl564
  have cl619 := rup619 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl582 cl584 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl196 cl585 cl538 cl382 cl185 cl524 cl602 cl256 cl217 cl232 cl255 cl318 cl322 cl352 cl511 cl11 cl258 cl458 cl474 cl612 cl595 cl218 cl328 cl443 cl444 cl465 cl466 cl15 cl473 cl19 cl272 cl616 cl4 cl369 cl2 cl401 cl402 cl18
  have cl620 := rup620 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl619 cl564 cl351 cl350 cl321 cl302 cl196 cl256 cl618 cl15 cl328 cl334 cl612 cl11 cl258
  have cl621 := rup621 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl196 cl256 cl619 cl564 cl302 cl321 cl350 cl351 cl620 cl474 cl11 cl334 cl356 cl15
  have cl622 := rup622 P cl196 cl232 cl357 cl564 cl15 cl321
  have cl623 := rup623 P cl321 cl322 cl564
  have cl624 := rup624 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl292 cl298 cl8
  have cl625 := rup625 P cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl295 cl294 cl291 cl296 cl13
  have cl626 := rup626 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl583 cl584 cl621 cl468 cl297 cl293 cl585 cl295 cl294 cl185 cl524 cl254 cl214 cl624 cl625 cl8 cl412 cl13 cl464 cl492 cl522
  have cl627 := rup627 P cl582 cl584 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl621 cl500 cl354 cl219 cl585 cl538 cl382 cl185 cl524 cl602 cl218 cl443 cl444 cl616 cl4 cl369 cl2 cl401 cl402 cl18
  have cl628 := rup628 P cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl295 cl294 cl305 cl315 cl597 cl13 cl283 cl284 cl309 cl562
  have cl629 := rup629 P cl147 cl146 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl257 cl295 cl294 cl240 cl239 cl304 cl361 cl419 cl497 cl13 cl12 cl347
  have cl630 := rup630 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl283 cl409 cl17
  have cl631 := rup631 P cl582 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl585 cl621 cl238 cl293 cl297 cl468 cl627 cl626 cl470 cl595 cl615 cl452 cl629 cl275 cl564 cl418 cl353 cl206 cl472 cl257 cl500 cl455 cl354 cl277 cl219 cl203 cl538 cl240 cl239 cl602 cl396 cl401 cl402 cl551 cl4 cl242 cl628 cl18 cl271 cl344 cl630 cl12 cl284 cl490 cl17
  have cl632 := rup632 P cl583 cl584 cl172 cl171 cl168 cl167 cl83 cl82 cl81 cl80 cl79 cl78 cl77 cl76 cl582 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl585 cl538 cl382 cl240 cl239 cl185 cl524 cl602 cl621 cl203 cl219 cl238 cl277 cl293 cl297 cl354 cl455 cl468 cl500 cl627 cl626 cl257 cl470 cl595 cl615 cl275 cl472 cl452 cl564 cl206 cl353 cl418 cl629 cl631 cl522 cl2 cl204 cl205 cl369 cl16 cl4 cl242 cl220 cl221 cl594 cl596 cl628 cl12 cl18 cl284 cl601 cl271 cl17
  have cl633 := rup633 P cl584 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl333 cl250 cl632 cl585 cl382 cl185 cl524 cl256 cl396 cl613 cl2 cl605 cl611 cl200 cl209 cl421 cl612 cl258 cl604 cl11 cl356
  have cl634 := rup634 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl258 cl333 cl250 cl632 cl256 cl611 cl604 cl200 cl421 cl356 cl11
  have cl635 := rup635 P cl324 cl325 cl494 cl20
  have cl636 := rup636 P cl584 cl582 cl561 cl632 cl585 cl538 cl382 cl185 cl524 cl602 cl250 cl333 cl633 cl4 cl369 cl2 cl635 cl611 cl199 cl209 cl612 cl595 cl308 cl634 cl604 cl226 cl499 cl484 cl274 cl449 cl577 cl21 cl498
  have cl637 := rup637 P cl582 cl561 cl481 cl484 cl308 cl580 cl226 cl585 cl199 cl209 cl317 cl445 cl595 cl15 cl577 cl274 cl449 cl498 cl21
  have cl638 := rup638 P cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl455 cl277 cl238 cl585 cl443 cl636 cl344 cl271 cl240 cl239 cl264 cl265 cl489 cl17 cl12 cl289
  have cl639 := rup639 P cl582 cl584 cl185 cl524 cl585 cl382 cl602 cl538 cl443 cl632 cl613 cl4 cl369 cl2 cl580 cl257 cl638 cl635 cl611 cl637
  have cl640 := rup640 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl249 cl251 cl8
  have cl641 := rup641 P cl582 cl585 cl443 cl632 cl538 cl602 cl580 cl613 cl4 cl639 cl612 cl209 cl640 cl635 cl611
  have cl642 := rup642 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl254 cl214 cl327 cl414 cl8
  have cl643 := rup643 P cl584 cl582 cl632 cl585 cl538 cl382 cl185 cl524 cl602 cl612 cl640 cl209 cl642 cl611 cl605 cl635 cl2 cl4 cl396
  have cl644 := rup644 P cl584 cl582 cl632 cl585 cl538 cl382 cl185 cl524 cl602 cl326 cl605 cl635 cl2 cl4 cl396
  have cl645 := rup645 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl329 cl334 cl415 cl11
  have cl646 := rup646 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl256 cl641 cl585 cl443 cl643 cl258 cl645 cl644 cl632 cl611 cl604 cl200 cl421 cl356 cl11
  have cl647 := rup647 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl200 cl421 cl11
  have cl648 := rup648 P cl561 cl186 cl255 cl350 cl411 cl15 cl198 cl247 cl21
  have cl649 := rup649 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl561 cl644 cl585 cl256 cl443 cl641 cl643 cl258 cl645 cl646 cl417 cl648 cl11 cl190 cl270 cl351 cl352 cl15 cl198 cl247 cl21
  have cl650 := rup650 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl561 cl644 cl256 cl645 cl648 cl11 cl190 cl270 cl351 cl352 cl15 cl198 cl247 cl21
  have cl651 := rup651 P cl561 cl583 cl584 cl172 cl171 cl168 cl167 cl83 cl82 cl81 cl80 cl79 cl78 cl77 cl76 cl644 cl632 cl185 cl524 cl233 cl234 cl258 cl643 cl252 cl328 cl611 cl199 cl201 cl202 cl317 cl341 cl459 cl15 cl198 cl247 cl21 cl442 cl551 cl522 cl204 cl205 cl16
  have cl652 := rup652 P cl561 cl651 cl644 cl632 cl256 cl645 cl650 cl232 cl356 cl357 cl417 cl15 cl611 cl198 cl247 cl199 cl21
  have cl653 := rup653 P cl561 cl652 cl580 cl644 cl632 cl232 cl356 cl357 cl417 cl15 cl611 cl198 cl247 cl199 cl21
  have cl654 := rup654 P cl97 cl96 cl90 cl89 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl583 cl584 cl124 cl123 cl117 cl116 cl115 cl114 cl113 cl112 cl111 cl110 cl109 cl108 cl652 cl455 cl277 cl238 cl585 cl240 cl239 cl185 cl524 cl254 cl214 cl249 cl250 cl251 cl252 cl263 cl264 cl265 cl489 cl590 cl8 cl17 cl522 cl257 cl289 cl488 cl12
  have cl655 := rup655 P cl582 cl584 cl162 cl161 cl160 cl159 cl169 cl130 cl129 cl95 cl94 cl93 cl92 cl91 cl644 cl652 cl580 cl632 cl654 cl611 cl317 cl354 cl219 cl649 cl585 cl538 cl382 cl185 cl524 cl602 cl604 cl643 cl15 cl218 cl444 cl501 cl616 cl4 cl369 cl2 cl401 cl402 cl18
  have cl656 := rup656 P cl561 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl652 cl655 cl274 cl644 cl580 cl632 cl654 cl611 cl199 cl449 cl21 cl498 cl456 cl499 cl209 cl595 cl585 cl465 cl466 cl19
  have cl657 := rup657 P cl582 cl584 cl185 cl585 cl602 cl524 cl382 cl538 cl632 cl644 cl652 cl580 cl654 cl611 cl656 cl643 cl613 cl637 cl4 cl2 cl369
  have cl658 := rup658 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl189 cl269 cl410 cl7
  have cl659 := rup659 P cl593 cl207 cl300 cl20 cl15 cl588
  have cl660 := rup660 P cl593 cl187 cl222 cl15 cl20 cl588
  have cl661 := rup661 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl658 cl593 cl659 cl660 cl7 cl224 cl420 cl542 cl20 cl588
  have cl662 := rup662 P cl224 cl420 cl542 cl20 cl588
  have cl663 := rup663 P cl588 cl445 cl20
  have cl664 := rup664 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl408 cl223 cl190 cl357 cl11
  have cl665 := rup665 P cl258 cl648 cl231 cl661 cl664 cl593 cl15 cl663
  have cl666 := rup666 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl648 cl258 cl231 cl661 cl223 cl408 cl665 cl270 cl356 cl11
  have cl667 := rup667 P cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl258 cl231 cl270 cl356 cl658 cl223 cl408 cl11
  have cl668 := rup668 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl258 cl231 cl187 cl300 cl420 cl664 cl7
  have cl669 := rup669 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl561 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl258 cl231 cl648 cl667 cl668 cl15 cl196 cl198 cl247 cl666 cl253 cl259 cl261 cl417 cl7 cl515 cl223 cl408 cl21 cl11 cl351
  have cl670 := rup670 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl258 cl231 cl192 cl335 cl413 cl7 cl223 cl408 cl645
  have cl671 := rup671 P cl584 cl582 cl326 cl623 cl605 cl635 cl182 cl382 cl538 cl2 cl396 cl397 cl4
  have cl672 := rup672 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl584 cl583 cl231 cl670 cl669 cl191 cl324 cl325 cl326 cl623 cl20 cl365 cl366 cl7 cl188 cl671 cl524 cl579 cl571 cl180 cl392 cl575 cl3 cl425 cl431 cl1
  have cl673 := rup673 P cl583 cl392 cl180 cl425 cl431 cl1
  have cl674 := rup674 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl324 cl623 cl326 cl325 cl20 cl366 cl365 cl191 cl188 cl193 cl7
  have cl675 := rup675 P cl584 cl583 cl324 cl671 cl674 cl524 cl579 cl571 cl180 cl392 cl673 cl575 cl3
  have cl676 := rup676 P cl583 cl584 cl579 cl180 cl392 cl395 cl673 cl575 cl3
  have cl677 := rup677 P cl675 cl253 cl300 cl413 cl659 cl15 cl196
  have cl678 := rup678 P cl675 cl187 cl259 cl335 cl660 cl15 cl196
  have cl679 := rup679 P cl75 cl74 cl59 cl58 cl657 cl43 cl42 cl29 cl28 cl27 cl26 cl25 cl24 cl23 cl22 cl675 cl188 cl193 cl536 cl677 cl678 cl7 cl192 cl261 cl420 cl661 cl15 cl196
  have cl680 := rup680 P cl679 cl524
  have cl681 := rup681 P cl679 cl676
  have cl682 := rup682 P cl681 cl195
  have cl683 := rup683 P cl681 cl239
  have cl684 := rup684 P cl681 cl240
  have cl685 := rup685 P cl681 cl294
  have cl686 := rup686 P cl681 cl295
  have cl687 := rup687 P cl681 cl342
  have cl688 := rup688 P cl681 cl382
  have cl689 := rup689 P cl681 cl538
  have cl690 := rup690 P cl675 cl22 cl23 cl24 cl25 cl26 cl27 cl28 cl29 cl42 cl43 cl657 cl58 cl59 cl74 cl75 cl658 cl677 cl678 cl7 cl192 cl261 cl420 cl661 cl15 cl196
  have cl691 := rup691 P cl675 cl260 cl223 cl408 cl645 cl648 cl664 cl189 cl224 cl261 cl542 cl593 cl196 cl588 cl20
  have cl692 := rup692 P cl561 cl247 cl198 cl408 cl260 cl223 cl199 cl647 cl21 cl232
  have cl693 := rup693 P cl675 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl561 cl260 cl223 cl408 cl645 cl648 cl664 cl593 cl15 cl196 cl198 cl247 cl588 cl692 cl20 cl417 cl515 cl11 cl21 cl351
  have cl694 := rup694 P cl675 cl41 cl40 cl107 cl106 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl223 cl260 cl408 cl645 cl648 cl693 cl270 cl356 cl11
  have cl695 := rup695 P cl694 cl690
  have cl696 := rup696 P cl695 cl225
  have cl697 := rup697 P cl695 cl230
  have cl698 := rup698 P cl695 cl246
  have cl699 := rup699 P cl76 cl77 cl78 cl79 cl80 cl81 cl82 cl83 cl167 cl168 cl171 cl172 cl584 cl680 cl583 cl551 cl522 cl204 cl205 cl16
  have cl700 := rup700 P cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl356 cl270 cl249 cl251 cl252 cl262 cl263 cl264 cl265 cl266 cl267 cl8 cl348 cl11 cl203 cl277 cl446 cl467 cl17 cl242 cl699
  have cl701 := rup701 P cl681 cl292 cl625
  have cl702 := rup702 P cl584 cl680 cl583 cl464 cl492 cl522
  have cl703 := rup703 P cl147 cl146 cl686 cl685 cl145 cl144 cl178 cl149 cl143 cl142 cl148 cl141 cl140 cl139 cl298 cl412 cl13 cl702
  have cl704 := rup704 P cl695 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl681 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl463 cl293 cl297 cl468 cl485 cl478 cl701 cl703 cl8 cl299 cl465 cl466 cl19
  have cl705 := rup705 P cl681 cl177 cl176 cl158 cl157 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl299 cl465 cl466 cl19
  have cl706 := rup706 P cl695 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl460 cl493 cl208 cl210 cl212 cl10
  have cl707 := rup707 P cl695 cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl461 cl278 cl462 cl700 cl20 cl460 cl493 cl463 cl356 cl270 cl704 cl11 cl290 cl349 cl363 cl705 cl706 cl8 cl215 cl216 cl320 cl10
  have cl708 := rup708 P cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl215 cl216 cl320 cl10
  have cl709 := rup709 P cl582 cl689 cl368 cl369 cl4
  have cl710 := rup710 P cl91 cl92 cl93 cl94 cl95 cl129 cl130 cl169 cl159 cl160 cl161 cl162 cl688 cl584 cl680 cl616 cl709 cl2 cl401 cl402 cl18
  have cl711 := rup711 P cl695 cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl681 cl270 cl278 cl356 cl462 cl461 cl700 cl20 cl463 cl493 cl460 cl707 cl272 cl275 cl564 cl217 cl449 cl11 cl290 cl355 cl706 cl708 cl8 cl218 cl443 cl444 cl710
  have cl712 := rup712 P cl349 cl363 cl705
  have cl713 := rup713 P cl675 cl695 cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl485 cl318 cl648 cl711 cl622 cl564 cl11 cl351
  have cl714 := rup714 P cl199 cl407 cl20
  have cl715 := rup715 P cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl190 cl357 cl11
  have cl716 := rup716 P cl695 cl675 cl561 cl648 cl711 cl593 cl318 cl485 cl713 cl714 cl715 cl15 cl198 cl247 cl21
  have cl717 := rup717 P cl695 cl675 cl561 cl698 cl648 cl711 cl593 cl252 cl712 cl716 cl705 cl478 cl715 cl15 cl196 cl198 cl247 cl588 cl714 cl21 cl20 cl232 cl647
  have cl718 := rup718 P cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl232 cl352 cl11
  have cl719 := rup719 P cl675 cl561 cl41 cl40 cl107 cl106 cl698 cl39 cl38 cl37 cl36 cl35 cl34 cl33 cl32 cl31 cl30 cl648 cl711 cl593 cl715 cl15 cl196 cl198 cl247 cl718 cl21 cl351 cl714 cl11 cl417
  have cl720 := rup720 P cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl175 cl174 cl173 cl154 cl153 cl152 cl164 cl128 cl127 cl122 cl121 cl120 cl119 cl118 cl277 cl203 cl249 cl251 cl262 cl263 cl264 cl265 cl266 cl267 cl8 cl446 cl467 cl699 cl17 cl242
  have cl721 := rup721 P cl688 cl584 cl680 cl486 cl487 cl709 cl2
  have cl722 := rup722 P cl675 cl648 cl711 cl593 cl247 cl15 cl317 cl20 cl721
  have cl723 := rup723 P cl675 cl695 cl561 cl722 cl648 cl711 cl593 cl714 cl203 cl476 cl446 cl21 cl206 cl353 cl418 cl603 cl699
  have cl724 := rup724 P cl675 cl695 cl561 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl722 cl648 cl711 cl593 cl714 cl297 cl293 cl203 cl208 cl210 cl212 cl701 cl477 cl21 cl206 cl248 cl353 cl418 cl603 cl20 cl699 cl209 cl229 cl447 cl10
  have cl725 := rup725 P cl675 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl695 cl561 cl717 cl648 cl711 cl593 cl203 cl293 cl297 cl704 cl720 cl714 cl722 cl723 cl724 cl8 cl703 cl477 cl21 cl206 cl248 cl353 cl418 cl603 cl20 cl699 cl209 cl229 cl447 cl708
  have cl726 := rup726 P cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl209 cl229 cl708 cl8 cl208 cl210 cl212 cl10
  have cl727 := rup727 P cl675 cl648 cl711 cl588 cl475 cl15
  have cl728 := rup728 P cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl249 cl251 cl8
  have cl729 := rup729 P cl675 cl695 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl648 cl711 cl593 cl717 cl725 cl719 cl290 cl348 cl726 cl727 cl728 cl20 cl493 cl460 cl706 cl708 cl8
  have cl730 := rup730 P cl561 cl695 cl675 cl729 cl345 cl275 cl648 cl711 cl593 cl217 cl354 cl21 cl564 cl719 cl198 cl476 cl727 cl15 cl317 cl20 cl252 cl728
  have cl731 := rup731 P cl720 cl728 cl719 cl348
  have cl732 := rup732 P cl675 cl731 cl648 cl711 cl593 cl290 cl348 cl727 cl726 cl20
  have cl733 := rup733 P cl675 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl695 cl561 cl731 cl729 cl345 cl275 cl648 cl711 cl593 cl732 cl719 cl203 cl293 cl297 cl723 cl724 cl8 cl703 cl477 cl21 cl206 cl248 cl353 cl418 cl603 cl20 cl699 cl726 cl447
  have cl734 := rup734 P cl695 cl97 cl96 cl672 cl90 cl89 cl697 cl166 cl165 cl163 cl126 cl88 cl87 cl86 cl85 cl125 cl84 cl463 cl293 cl297 cl468 cl701 cl703 cl8
  have cl735 := rup735 P cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl697 cl89 cl90 cl672 cl96 cl97 cl695 cl733 cl463 cl493 cl460 cl734 cl719 cl290 cl708 cl706 cl8
  have cl736 := rup736 P cl219 cl355 cl719
  have cl737 := rup737 P cl681 cl729 cl272 cl730 cl735 cl218 cl736 cl444 cl710 cl443
  have cl738 := rup738 P cl737 cl192
  have cl739 := rup739 P cl737 cl327
  have cl740 := rup740 P cl737 cl328
  have cl741 := rup741 P cl737 cl329
  have cl742 := rup742 P cl737 cl330
  have cl743 := rup743 P cl737 cl333
  have cl744 := rup744 P cl737 cl334
  have cl745 := rup745 P cl737 cl335
  have cl746 := rup746 P cl737 cl413
  have cl747 := rup747 P cl737 cl414
  have cl748 := rup748 P cl737 cl415
  have cl749 := rup749 P cl737 cl416
  have cl750 := rup750 P cl737 cl681 cl495
  have cl751 := rup751 P cl741 cl711
  have cl752 := rup752 P cl747 cl84 cl125 cl85 cl86 cl87 cl88 cl126 cl163 cl165 cl166 cl697 cl739 cl89 cl90 cl672 cl740 cl96 cl97 cl8
  have cl753 := rup753 P cl752 cl337
  have cl754 := rup754 P cl752 cl340
  have cl755 := rup755 P cl752 cl348
  have cl756 := rup756 P cl752 cl695 cl463
  have cl757 := rup757 P cl752 cl695 cl476
  have cl758 := rup758 P cl755 cl698 cl737 cl645
  have cl759 := rup759 P cl758 cl203
  have cl760 := rup760 P cl758 cl219
  have cl761 := rup761 P cl758 cl226
  have cl762 := rup762 P cl758 cl238
  have cl763 := rup763 P cl758 cl277
  have cl764 := rup764 P cl758 cl293
  have cl765 := rup765 P cl758 cl297
  have cl766 := rup766 P cl758 cl354
  have cl767 := rup767 P cl758 cl695 cl485
  have cl768 := rup768 P cl758 cl695 cl478
  have cl769 := rup769 P cl758 cl740 cl720
  have cl770 := rup770 P cl758 cl752 cl446
  have cl771 := rup771 P cl758 cl752 cl467
  have cl772 := rup772 P cl769 cl756 cl754 cl714
  have cl773 := rup773 P cl750 cl763 cl771 cl770 cl759 cl757 cl772 cl561 cl177 cl176 cl767 cl158 cl157 cl768 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl341 cl201 cl202 cl699 cl442 cl21 cl345 cl242 cl573 cl279 cl280 cl19
  have cl774 := rup774 P cl750 cl763 cl771 cl770 cl759 cl757 cl772 cl561 cl681 cl177 cl176 cl767 cl158 cl157 cl768 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl341 cl201 cl202 cl699 cl442 cl21 cl345 cl242 cl573 cl451 cl453 cl19
  have cl775 := rup775 P cl759 cl770 cl771 cl763 cl750 cl561 cl772 cl757 cl583 cl680 cl584 cl582 cl689 cl57 cl56 cl55 cl54 cl53 cl52 cl51 cl50 cl49 cl48 cl47 cl46 cl45 cl44 cl177 cl176 cl767 cl158 cl157 cl768 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl201 cl202 cl341 cl699 cl242 cl442 cl573 cl21 cl345 cl441 cl522 cl396 cl397 cl4 cl773 cl774 cl10 cl281 cl491 cl19
  have cl776 := rup776 P cl561 cl772 cl757 cl248 cl721 cl21
  have cl777 := rup777 P cl776 cl756 cl754 cl769 cl20
  have cl778 := rup778 P cl777 cl201
  have cl779 := rup779 P cl777 cl202
  have cl780 := rup780 P cl777 cl209
  have cl781 := rup781 P cl777 cl229
  have cl782 := rup782 P cl777 cl317
  have cl783 := rup783 P cl777 cl341
  have cl784 := rup784 P cl777 cl773
  have cl785 := rup785 P cl777 cl774
  have cl786 := rup786 P cl781 cl780 cl777 cl775
  have cl787 := rup787 P cl779 cl770 cl759 cl778 cl783 cl699
  have cl788 := rup788 P cl787 cl242
  have cl789 := rup789 P cl787 cl777 cl442
  have cl790 := rup790 P cl788 cl750 cl763 cl771 cl573
  have cl791 := rup791 P cl789 cl757 cl772 cl561 cl21
  have cl792 := rup792 P cl791 cl247
  have cl793 := rup793 P cl791 cl345
  have cl794 := rup794 P cl791 cl777 cl441
  have cl795 := rup795 P cl794 cl584 cl680 cl583 cl522
  have cl796 := rup796 P cl795 cl392
  have cl797 := rup797 P cl795 cl395
  have cl798 := rup798 P cl795 cl396
  have cl799 := rup799 P cl795 cl397
  have cl800 := rup800 P cl795 cl399
  have cl801 := rup801 P cl795 cl400
  have cl802 := rup802 P cl795 cl401
  have cl803 := rup803 P cl795 cl402
  have cl804 := rup804 P cl795 cl673
  have cl805 := rup805 P cl796 cl794 cl583 cl575
  have cl806 := rup806 P cl798 cl709
  have cl807 := rup807 P cl799 cl798 cl689 cl582 cl4
  have cl808 := rup808 P cl807 cl403
  have cl809 := rup809 P cl807 cl404
  have cl810 := rup810 P cl807 cl177 cl176 cl767 cl790 cl158 cl157 cl768 cl793 cl156 cl155 cl138 cl137 cl136 cl135 cl134 cl133 cl132 cl131 cl281 cl491 cl19
  have cl811 := rup811 P cl681 cl795 cl809 cl761 cl753 cl105 cl179 cl696 cl808 cl104 cl103 cl170 cl151 cl102 cl101 cl100 cl99 cl150 cl98 cl336 cl482 cl496 cl9
  have cl812 := rup812 P cl811 cl131 cl132 cl133 cl134 cl135 cl136 cl137 cl138 cl155 cl156 cl793 cl768 cl157 cl158 cl790 cl767 cl176 cl177 cl19
  have cl813 := rup813 P cl812 cl338
  have cl814 := rup814 P cl812 cl339
  have cl815 := rup815 P cl812 cl681 cl483
  have cl816 := rup816 P cl814 cl813 cl98 cl150 cl99 cl100 cl101 cl102 cl151 cl170 cl103 cl104 cl808 cl696 cl179 cl105 cl815 cl753 cl761 cl809 cl9
  exact cl816

#print axioms no_assignment
end E827Upper.Chamber34293612544
