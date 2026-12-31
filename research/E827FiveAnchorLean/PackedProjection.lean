module

public import E827FiveAnchorLean.Packed

/-! Unnormalized sparse products for exact packed elimination checks. -/

@[expose] public section

namespace E827.FiveAnchor.Certificate

open E827.FiveAnchor.Certificate.Packed

def rawProduct (p q : Sparse) : Sparse := p.flatMap (fun t => timesTerm t q)

theorem eval_rawProduct {R : Type*} [CommRing R] (x : ℕ → R) (p q : Sparse) :
    eval x (rawProduct p q) = eval x p * eval x q := by
  induction p with
  | nil => simp [rawProduct]
  | cons a p ih =>
    change eval x (timesTerm a q ++ rawProduct p q) = _
    simp [eval_timesTerm,ih,add_mul]

end E827.FiveAnchor.Certificate
