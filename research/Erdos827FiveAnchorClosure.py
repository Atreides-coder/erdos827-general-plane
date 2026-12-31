"""Certificate for the remaining thirteen-point case with the five fixed anchors.

Requires Singular 4.4, SymPy 1.14 and python-flint 0.9. Run with assertions.
The coordinates are six times the Cartesian coordinates in the problem.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import lcm
from pathlib import Path
from fractions import Fraction
import re
import subprocess
import tempfile

from flint import arb, ctx, fmpq, fmpz, fmpz_poly, fmpq_mpoly_ctx, fmpz_mpoly_ctx, nmod_mpoly_ctx, nmod_poly
from sympy import Poly, Pow, Rational, expand, sqrt, symbols

from Erdos827ExceptionalFifth import FIXED
from Erdos827ExceptionalIsolated import possible_collision
from Erdos827ExceptionalIsolatedOnCurve import roots
from Erdos827ExceptionalOutsideSupportsGraph import certified_zero
from Erdos827ExceptionalSixth import SPECIAL
from Erdos827ExceptionalSupportedCompatibility import determinant, distance_numerator

ROOT = Path(__file__).resolve().parent
BLOCKS = ((1,2,13,14), (6,7), (8,9), (0,3,4,5), (10,11,12,15,16,17))
HYPERBOLAS = (15,16)
VARIABLES = symbols("s t a")
S, T, ALPHA = VARIABLES
QQ = fmpq_mpoly_ctx.get(("s","t","a"))
ZZ = fmpz_mpoly_ctx.get(("s","t","a"))
ST = fmpz_mpoly_ctx.get(("s","t"))
PRIME=1000003
MOD=nmod_mpoly_ctx.get(("s","t"),PRIME)
OLD = tuple(tuple(map(arb,p)) for p in FIXED)
OLD_TRI = tuple(combinations(OLD,3))
OLD_QUAD = tuple(combinations(OLD,4))


def supports():
    """Return the chord, a parametrization anchor, quadratic terms, and radical."""
    from Erdos827ExceptionalFifth import (
        RING, alternatives, assemble_circles, check_fixed, forbidden,
    )

    good, radii = check_fixed()
    excluded = forbidden()
    windows = [alternatives(t,excluded) for t in good]
    common = set(windows[0]) & set(windows[1])
    assert len(common) == 14
    rational_circles = assemble_circles(radii,excluded)
    assert len(rational_circles) == 11 and set(rational_circles) <= common
    constructed = []
    represented = set()
    for i,j in combinations(range(3),2):
        x,y = FIXED[i]
        u,v = FIXED[j]
        dx,dy = u-x,v-y
        length = dx*dx+dy*dy
        for radius in radii:
            four_radius = 36*Rational(radius.numerator,radius.denominator)
            ratio = sqrt((four_radius-length)/length)
            for sign in (-1,1):
                cx=(x+u-sign*ratio*dy)/2
                cy=(y+v+sign*ratio*dx)/2
                if any(expand((a-cx)**2+(b-cy)**2-four_radius/4)==0
                       for k,(a,b) in enumerate(FIXED) if k not in (i,j)):
                    continue
                xvar,yvar=symbols("X Y")
                circle=(xvar-cx)**2+(yvar-cy)**2-four_radius/4
                rads = list(ratio.atoms(Pow))
                if ratio.is_Rational:
                    polynomial=Poly(circle,xvar,yvar)
                else:
                    assert len(rads)==1 and rads[0].exp==Rational(1,2)
                    radical=rads[0]
                    mate=circle.xreplace({radical:-radical})
                    polynomial=Poly(expand(circle*mate),xvar,yvar)
                denom=lcm(*(int(c.q) for c in polynomial.coeffs()))
                f=RING.from_dict({m:int(denom*c) for m,c in polynomial.terms()})
                f=f//f.content()
                assert str(f) in rational_circles
                represented.add(str(f))
                constructed.append(((i,j),(1,0,1,-2*cx,-2*cy),ratio))
    assert len(constructed)==15 and represented==set(rational_circles)
    constructed.extend([
        ((0,2),(3,2,-3,-45,45),0),
        ((0,2),(3,-2,-3,-45,45),0),
        ((1,1),None,0),
    ])
    from Erdos827ExceptionalFifth import X,Y
    assert common-represented == {
        str(3*X**2+2*X*Y-45*X-3*Y**2+45*Y-72),
        str(3*X**2-2*X*Y-45*X-3*Y**2+45*Y+72),
        str(X-Y),
    }
    return constructed


CURVES = supports()


def radicals(i,j):
    return tuple(dict.fromkeys(next(iter(r.atoms(Pow))) for r in (CURVES[i][2],CURVES[j][2])
                               if r != 0 and not r.is_Rational))


@cache
def field(i,j):
    """Represent all radicals in Q(alpha), with alpha their positive sum."""
    parts=radicals(i,j)
    if not parts:
        return None,{}
    if len(parts)==1:
        return ALPHA**2-int(parts[0]**2),{parts[0]:ALPHA}
    r,s=parts
    m,n=int(r*r),int(s*s)
    # alpha^-1 follows immediately from alpha's quartic equation.
    inv=(2*(m+n)*ALPHA-ALPHA**3)/(m-n)**2
    rho=(ALPHA+(m-n)*inv)/2
    return ALPHA**4-2*(m+n)*ALPHA**2+(m-n)**2,{r:rho,s:ALPHA-rho}


def parameterization(i,t,replacements):
    """Chord direction is the only omitted slope; its second point is an anchor."""
    (j,k),conic,_=CURVES[i]
    if conic is None:
        return (t,t,1)
    x,y=FIXED[j]
    a,b,c,d,e=(expand(z).subs(replacements) for z in conic)
    dx,dy=FIXED[k][0]-x,FIXED[k][1]-y
    u,v=-dy+dx*t,dx+dy*t
    quadratic=a*u*u+b*u*v+c*v*v
    linear=(2*a*x+b*y+d)*u+(b*x+2*c*y+e)*v
    return tuple(map(expand,(x*quadratic-u*linear,y*quadratic-v*linear,quadratic)))


def singular_text(expression):
    return re.sub(r"\*\*([0-9]+)",r"^(\1)",str(expression))


def singular_groups(i,j,work):
    m,sub=field(i,j)
    cmd="ring R=0,(s,t),dp;\n" if m is None else "ring R=(0,a),(s,t),dp;\n"
    cmd+="short=0;\n"
    if m is not None:
        cmd+="minpoly="+singular_text(m)+";\n"
    cmd+=(ROOT/"Erdos827FiveAnchorSupportPairs.lib").read_text()
    points=tuple((*p,1) for p in FIXED)+(parameterization(i,S,sub),parameterization(j,T,sub))
    for k,point in enumerate(points):
        cmd+=f"vector p{k}=["+",".join(map(singular_text,point))+"];\n"
    cmd+='int answer=runpair(list(p0,p1,p2,p3,p4,p5,p6));\n"RESULT "+string(answer);\nquit;\n'
    src=Path(work)/f"{i:02}-{j:02}.sing"
    src.write_text(cmd)
    result=subprocess.run(["Singular","-q",str(src)],capture_output=True,text=True,check=True)
    lines=result.stdout.splitlines()
    assert "RESULT 1" in lines and not any(x.lstrip().startswith("?") for x in lines),result.stdout[-1500:]
    return lines


def split_terms(text):
    return re.findall(r"(?:[+-]?)(?:\([^()]*\)|[^()+-])+",text)


def parse_polynomial(text):
    """Read Singular's short=0 print format and clear scalar denominators."""
    data={}
    for item in split_terms(text):
        sign=-1 if item.startswith("-") else 1
        item=item.lstrip("+-")
        match=re.search(r"(?:\*|^)([st](?:\^\d+)?(?:\*[st](?:\^\d+)?)?)$",item)
        if match:
            coeff=item[:match.start()] or "1"
            degrees={v[0]:int(v[2:] or 1) for v in match.group(1).split("*")}
            i,j=degrees.get("s",0),degrees.get("t",0)
        else:
            coeff=item
            i=j=0
        for term in split_terms(coeff.strip("()")):
            sgn=-1 if term.startswith("-") else 1
            term=term.lstrip("+-")
            match=re.search(r"(?:\*|^)a(?:(?:\^)?(\d+))?$",term)
            if match:
                c=term[:match.start()] or "1"
                k=int(match.group(1) or 1)
            else:
                c,k=term,0
            assert (i,j,k) not in data
            data[i,j,k]=Fraction(c)*sgn*sign
    scale=lcm(*(c.denominator for c in data.values()))
    return ZZ.from_dict({k:int(scale*c) for k,c in data.items()})


def from_sympy(p):
    return QQ.from_dict({m:fmpq(int(c.p),int(c.q)) for m,c in Poly(p,*VARIABLES).terms()})


def integral(p):
    frac=list(p.terms())
    scale=lcm(*(int(c.denominator) for _,c in frac))
    return ZZ.from_dict({m:int(c*scale) for m,c in frac})


def field_polynomial(i,j):
    m,_=field(i,j)
    if m is None:
        return (0,1)
    return tuple(int(c) for c in reversed(Poly(m,ALPHA).all_coeffs()))


@cache
def norm_factors(text,coeffs):
    f=parse_polynomial(text)
    if coeffs!=(0,1):
        a=ZZ.gen(2)
        f=f.resultant(sum(c*a**i for i,c in enumerate(coeffs)),2)
        assert f
    assert all(k==0 for (i,j,k),c in f.terms())
    g=ST.from_dict({(i,j):int(c) for (i,j,k),c in f.terms()})
    return tuple(str(p) for p,_ in g.factor()[1])


def emit_groups(task):
    i,j,work=task
    lines=singular_groups(i,j,work)
    data=None
    if "DEGENERATE" not in lines:
        coeffs=field_polynomial(i,j)
        groups=[]
        for line in lines:
            if line=="WINDOW":
                groups.append(set())
            elif line.startswith("POLY "):
                groups[-1].update(norm_factors(line[5:],coeffs))
        assert len(groups)>=2
        data=[sorted(g) for g in groups]
    import json
    (Path(work)/f"{i:02}-{j:02}.json").write_text(json.dumps(data))
    return i,j


@cache
def rational_windows(i,j,work):
    import json
    data=json.loads((Path(work)/f"{i:02}-{j:02}.json").read_text())
    if data is None:
        return None
    groups=tuple(sorted((tuple(g) for g in data),key=len))
    polys={}
    for name in set().union(*groups):
        f=parse_polynomial(name.replace(" ",""))
        assert all(k==0 for (s,t,k),c in f.terms())
        polys[name]=ST.from_dict({(s,t):c for (s,t,k),c in f.terms()})
    return groups,polys


def univariate(f,axis):
    """The caller eliminated the variable at axis."""
    out=[0]*(f.degrees()[1-axis]+1)
    for ij,c in f.terms():
        assert not ij[axis]
        out[ij[1-axis]]=int(c)
    return fmpz_poly(out)


def integer_factors(f):
    return {tuple(map(int,g.coeffs())) for g,_ in f.factor()[1]}


def pair_projections(groups,polys,axis):
    """Project the simultaneous union-of-zero-sets constraints."""
    @cache
    def result(f,g):
        value=polys[f].resultant(polys[g],axis)
        assert value
        return univariate(value,axis)

    possible=set()
    for f in groups[0]:
        others=[g for g in groups[1:] if f not in g]
        assert others, f"Common curve in two slope variables: {f}"
        local=set()
        for g in others[0]:
            local.update(integer_factors(result(f,g)))
        for group in others[1:]:
            if not local:
                break
            retain=set()
            for g in group:
                r=result(f,g)
                for h in local-retain:
                    if not r%fmpz_poly(list(h)):
                        retain.add(h)
                if local==retain:
                    break
            local=retain
        possible.update(local)
    return sorted(possible)


def ar(x):
    if x.is_Rational:
        return arb(fmpq(int(x.p),int(x.q)))
    if x.is_Add:
        return sum((ar(v) for v in x.args),arb(0))
    if x.is_Mul:
        from math import prod
        return prod(ar(v) for v in x.args)
    if x.is_Pow and x.exp==Rational(1,2):
        return ar(x.base).sqrt()
    raise ValueError(x)


@cache
def interval_coefficients(i):
    return tuple(tuple(ar(v) for v in reversed(Poly(p,S).all_coeffs()))
                 for p in parameterization(i,S,{}))


def point(i,value):
    def evaluate(coeffs):
        v=arb(0)
        for c in reversed(coeffs):
            v=v*value+c
        return v
    x,y,z=map(evaluate,interval_coefficients(i))
    if z.contains(0):
        return None
    return x/z,y/z


def potential_slopes(i,polynomials):
    for h in sorted(polynomials):
        for j,(t,_) in enumerate(roots(h)):
            p=point(i,t)
            if p is None:
                den=integral(from_sympy(parameterization(i,S,{})[2]))
                assert certified_zero(den,(t,arb(0),arb(0)),(h,(0,1),(0,1)))
                continue
            if all(possible_collision((*three,p)) for three in OLD_QUAD):
                yield p,(i,h,j),t


def point_at(vertex):
    i,coeffs,index=vertex
    t=roots(coeffs)[index][0]
    p=point(i,t)
    assert p is not None
    return p,t


def circle_det_homogeneous(p,q,r,z):
    d=distance_numerator
    return (d(p,z)*q[2]*r[2]*determinant(q,r,z)
            -d(q,z)*p[2]*r[2]*determinant(p,r,z)
            +d(r,z)*p[2]*q[2]*determinant(p,q,z))


@cache
def position_tests(i,j):
    m,sub=field(i,j)
    M=None if m is None else from_sympy(m)
    p,q=(tuple(map(from_sympy,parameterization(k,u,sub))) for k,u in ((i,S),(j,T)))
    fixed=tuple(tuple(map(QQ.constant,(*v,1))) for v in FIXED)
    special=tuple(tuple(map(QQ.constant,(*v,1))) for v in SPECIAL)

    def convert(tests):
        return tuple(integral(f if M is None else f%M) for f in tests if f)

    def single(p):
        return convert([p[0]*p[1]-36*p[2]**2]
                       + [distance_numerator(p,a) for a in (*fixed,*special)]
                       + [determinant(a,b,p) for a,b in combinations(fixed,2)]
                       + [circle_det_homogeneous(a,b,c,p) for a,b,c in combinations(fixed,3)])

    pair=convert([distance_numerator(p,q)]
                 +[determinant(a,p,q) for a in fixed]
                 +[circle_det_homogeneous(a,b,p,q) for a,b in combinations(fixed,2)])
    return single(p),single(q),pair,sum((ar(a) for a in radicals(i,j)),arb(0)),field_polynomial(i,j)


def excluded(tests,coords,coeffs):
    return any(certified_zero(f,coords,coeffs) for f in tests if f)


def block_pairs(task):
    i,j,work=task
    data=rational_windows(i,j,work)
    if data is None:
        return i,j,[]
    groups,polys=data
    left=pair_projections(groups,polys,1)
    right=pair_projections(groups,polys,0)
    pa,pb,pair,z,m=position_tests(i,j)
    first=[(p,u,t) for p,u,t in potential_slopes(i,left)
           if not excluded(pa,(t,arb(0),z),(u[1],(0,1),m))]
    second=[(q,v,s) for q,v,s in potential_slopes(j,right)
            if not excluded(pb,(arb(0),s,z),((0,1),v[1],m))]
    valid=[]
    for p,u,t in first:
        for q,v,s in second:
            if (all(possible_collision((*a,p,q)) for a in OLD_TRI)
                    and not excluded(pair,(t,s,z),(u[1],v[1],m))):
                valid.append((u,v))
    return i,j,valid


def mod_poly(f):
    return nmod_poly([int(c)%PRIME for c in f.coeffs()],PRIME)


@cache
def reduced(text):
    f=parse_polynomial(text.replace(" ",""))
    return MOD.from_dict({(s,t):int(c)%PRIME for (s,t,k),c in f.terms() if k==0})


def anchored_windows(source,target,h,work):
    i,j=min(source,target),max(source,target)
    axis=int(source>target)
    data=rational_windows(i,j,work)
    if data is None:
        return [()]
    groups,polys=data
    m=sum(c*ST.gen(axis)**k for k,c in enumerate(h))
    # A window with an identically zero resultant contributes no restriction.
    return [tuple((f,h,axis) for f in g) for g in groups if all(polys[f]%m for f in g)]


@cache
def source_polynomial(h,axis):
    m=sum(c*ST.gen(axis)**k for k,c in enumerate(h))
    residue=sum((c%PRIME)*MOD.gen(axis)**k for k,c in enumerate(h))
    return m,residue


@cache
def integer_bivariate(f):
    g=parse_polynomial(f.replace(" ",""))
    return ST.from_dict({(i,j):c for (i,j,k),c in g.terms() if not k})


@cache
def modular_result(witness):
    f,h,axis=witness
    m,m_mod=source_polynomial(h,axis)
    F=integer_bivariate(f)
    g=reduced(f)
    if m_mod.degrees()[axis]!=m.degrees()[axis] or g.degrees()[axis]!=F.degrees()[axis]:
        return None,False
    R=g.resultant(m_mod,axis)
    if not R:
        return None,False
    coeffs=[0]*(R.degrees()[1-axis]+1)
    for ij,c in R.terms():
        assert not ij[axis]
        coeffs[ij[1-axis]]=int(c)
    residue=nmod_poly(coeffs,PRIME)
    full=residue.degree()==F.degrees()[1-axis]*(len(h)-1)
    return residue,full


@cache
def exact_result(witness):
    f,h,axis=witness
    m,_=source_polynomial(h,axis)
    r=integer_bivariate(f).resultant(m,axis)
    assert r
    return univariate(r,axis)


@cache
def joint_projection(i,j,h,k,target,work):
    if target in (i,j) and target not in HYPERBOLAS:
        return ()
    groups=anchored_windows(i,target,h,work)+anchored_windows(j,target,k,work)
    assert groups, (i,j,h,k,target)
    groups.sort(key=len)
    if not groups[0]:
        return ()
    keep=set()
    if len(groups)==1:
        for f in groups[0]:
            keep.update(integer_factors(exact_result(f)))
        return tuple(sorted(keep))
    # If a modular resultant has the full degree of its rational lift, any
    # common nonconstant factor survives reduction. Use up to four windows
    # for this first rejection, then reconstruct the surviving factors exactly.
    rhs=[[(g,modular_result(g)[0]) for g in group] for group in groups[1:5]]
    for f in groups[0]:
        residue,full=modular_result(f)
        if full and residue.degree()==0:
            continue
        r=residue if full else None
        for row in rhs:
            if r is None:
                break
            retain=nmod_poly([],PRIME)
            for _,g in row:
                if g is None:
                    retain=r
                    break
                meet=r.gcd(g)
                retain=meet if not retain else retain*(meet//retain.gcd(meet))
                if retain.degree()==r.degree():
                    break
            if not retain or retain.degree()==0:
                r=retain
                break
            r=retain
        if r is not None and r.degree()<1:
            continue
        for g,gmod in rhs[0]:
            if r is not None and gmod is not None and r.gcd(gmod).degree()==0:
                continue
            keep.update(integer_factors(exact_result(f).gcd(exact_result(g))))
    for group in groups[2:]:
        if not keep:
            break
        retain=set()
        for g in group:
            gmod,_=modular_result(g)
            for h0 in keep-retain:
                F=fmpz_poly(list(h0))
                hmod=mod_poly(F)
                if hmod.degree()==F.degree() and gmod is not None and gmod%hmod:
                    continue
                if not exact_result(g)%F:
                    retain.add(h0)
            if retain==keep:
                break
        keep=retain
    return tuple(sorted(keep))


def extends_pair(task):
    u,v,work=task
    i,h,_=u
    j,k,_=v
    q,tau=point_at(u)
    r,sigma=point_at(v)
    fixed=OLD+(q,r)
    windows=tuple(combinations(fixed,4))
    targets=[]
    for target in range(18):
        candidates=joint_projection(i,j,h,k,target,work)
        for p,w,t in potential_slopes(target,candidates):
            if not all(possible_collision((*s,p)) for s in windows):
                continue
            for n,g,val in ((i,h,tau),(j,k,sigma)):
                pa,pb,pair,z,m=position_tests(min(n,target),max(n,target))
                if n>target:
                    exclude=excluded((*pa,*pair),(t,val,z),(w[1],g,m))
                else:
                    exclude=excluded((*pb,*pair),(val,t,z),(g,w[1],m))
                if exclude:
                    break
            else:
                targets.append((p,target))
    if len(targets)<4:
        return len(targets),len(targets)
    # One on each circle and line. For the two hyperbolas, points on the same
    # support are allowed. Extra edges or duplicate vertices only weaken the bound.
    triples=tuple(combinations(fixed,3))
    adj=[set() for _ in targets]
    for a,b in combinations(range(len(targets)),2):
        p,i=targets[a]
        q,j=targets[b]
        if (i!=j or i in HYPERBOLAS) and all(possible_collision((*s,p,q)) for s in triples):
            adj[a].add(b)
    layer=[(i,) for i in range(len(targets))]
    size=0
    while layer and size<4:
        size+=1
        layer=[(*ids,j) for ids in layer for j in set.intersection(*(adj[i] for i in ids))]
    return len(targets),size


def initialize():
    assert fmpz(PRIME).is_prime()
    ctx.prec=256


def extend_batch(records):
    return [extends_pair(record) for record in records]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--jobs",type=int,default=5)
    args=parser.parse_args()
    initialize()
    with tempfile.TemporaryDirectory(prefix="erdos827-five-anchors-") as work:
        all_pairs=[(i,j,work) for i,j in combinations_with_replacement(range(18),2)
                   if i!=j or i in HYPERBOLAS]
        same_group=[(i,j,work) for block in BLOCKS
                    for i,j in combinations_with_replacement(block,2)
                    if i!=j or i in HYPERBOLAS]
        assert sorted(n for block in BLOCKS for n in block)==list(range(18))
        assert len(BLOCKS)==5 and len(same_group)==31
        with ProcessPoolExecutor(max_workers=args.jobs,initializer=initialize) as executor:
            list(executor.map(emit_groups,all_pairs))
            print("155 curve-pair collision systems generated.",flush=True)
            records=[]
            for i,j,pairs in executor.map(block_pairs,same_group):
                print(f"Same group {i:2d},{j:2d}: {len(pairs):3d} pairs.",flush=True)
                records.extend((u,v,work) for u,v in pairs)
            batches=defaultdict(list)
            for u,v,workdir in records:
                batches[u[:2],v[:2]].append((u,v,workdir))
            futures=[executor.submit(extend_batch,b) for b in batches.values()]
            sizes=[]
            checkpoint=50
            for future in as_completed(futures):
                sizes.extend(future.result())
                if len(sizes)>=checkpoint:
                    print(f"Checked {len(sizes)}/{len(records)} pairs.",flush=True)
                    checkpoint+=50
        assert all(size<4 for n,size in sizes), sizes
        print(f"All {len(sizes)} pairs verified. Additional support clique-size bounds: {dict(sorted(Counter(size for n,size in sizes).items()))}.")


if __name__=="__main__":
    main()
