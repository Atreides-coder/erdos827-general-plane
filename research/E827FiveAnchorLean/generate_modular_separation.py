"""Integer certificates for a modular Bézout identity separating two factor pools."""
from flint import fmpz_poly, nmod_poly
from generate_root_covers import lean_list

# Each prime used in a generated proof is independently checked in Lean.
PRIMES=(1000003,1000033,1000037,1000039,1000081,1000099,1000117)

def integers(p):
    return list(map(int,p.coeffs()))

def mod_poly(p,m):
    return nmod_poly([int(v)%m for v in p.coeffs()],m)

def lift(p):
    return fmpz_poly(integers(p))

def compact(p):
    if len(p)<8:
        return lean_list(p)
    blocks=[]
    start=0
    while start<len(p):
        chunk=p[start:start+48]
        digits=[2*z if z>=0 else -2*z-1 for z in chunk]
        bits=max(1,max(z.bit_length() for z in digits))
        n=min(len(chunk),max(1,6000//bits))
        packed=sum(z<<(j*bits) for j,z in enumerate(digits[:n]))
        blocks.append(f"({n},{bits},{packed})")
        start+=n
    return "(WindowMod.unpack ["+",".join(blocks)+"])"

def product_tree(parts,m):
    if len(parts)==1:
        return f".leaf {compact(parts[0])}",fmpz_poly(list(parts[0]))
    mid=len(parts)//2
    l,a=product_tree(parts[:mid],m)
    r,b=product_tree(parts[mid:],m)
    raw=a*b
    out=lift(mod_poly(raw,m))
    quotient=(raw-out)//m
    assert raw==out+m*quotient
    return f".node ({l}) ({r}) {compact(integers(out))} {compact(integers(quotient))}",out

def emit_separation(name,prior,other,keep,prior_name,other_name,keep_name):
    deleted=sorted(prior-keep)
    other=sorted(other)
    if not deleted or not other:
        return [f"theorem {name} {{x : ℝ}} : HasRoot x {prior_name} → HasRoot x {other_name} → HasRoot x {keep_name} :=",
                "  cut_sound (by decide +kernel)",""]
    for m in PRIMES:
        if any(p[-1]%m==0 for p in deleted+other):
            continue
        lt,p=product_tree(deleted,m)
        rt,q=product_tree(other,m)
        d,u,v=mod_poly(p,m).xgcd(mod_poly(q,m))
        if d.is_one():
            break
    else:
        raise ArithmeticError("No separating prime in the search list")
    a,b=lift(u),lift(v)
    raw=a*p+b*q-1
    quotient=raw//m
    assert raw==m*quotient
    return [f"noncomputable def {name}Data : WindowMod.Separation := ⟨{lt},{rt},{compact(integers(a))},{compact(integers(b))},{compact(integers(quotient))}⟩",
            f"theorem {name}Valid : {name}Data.valid {m} {prior_name} {other_name} {keep_name} = true := by decide +kernel",
            f"theorem {name} {{x : ℝ}} : HasRoot x {prior_name} → HasRoot x {other_name} → HasRoot x {keep_name} := by",
            f"  let : Fact (Nat.Prime {m}) := ⟨by norm_num1⟩",
            f"  exact WindowMod.Separation.narrow {name}Valid",""]
