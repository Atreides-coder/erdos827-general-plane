"""Cross-check the geometry, the row index and the exceptional fibres."""
import ast
from collections import Counter
from itertools import combinations
from flint import fmpz_mpoly_ctx
import Erdos827FourMotion as m

R=fmpz_mpoly_ctx.get(tuple('abcdefgh'))
a,b,c,d=list(zip(R.gens()[::2],R.gens()[1::2]))
q,D=m.sq,m.area
cc=q(a,d)*D(b,c,d)-q(b,d)*D(a,c,d)+q(c,d)*D(a,b,d)
assert q(a,c)*q(a,d)*D(b,c,d)**2-q(b,c)*q(b,d)*D(a,c,d)**2==cc*m.Mark(a,b,c,d)
print("Common chord factorization: Z, 8 variables")

# Compare the cross products of squared radii with all coded factors.
def parts(tr):
    x,y,z=[m.Z if i==-1 else A[i] for i in tr]
    return q(x,y)*q(y,z)*q(z,x),D(x,y,z)**2
def yes(f,g):
    assert f and g
    r=next(iter(f.to_dict()))
    assert f*int(g.to_dict()[r])==g*int(f.to_dict()[r])
def crosscheck(i):
    global A
    A,F=m.getbase(i,0)
    allpairs={frozenset([u,v]) for u,v in combinations(combinations([-1,0,1,2,3],3),2)
              if -1 in u or -1 in v}
    for f,(ty,(d,e),wt,u,v) in zip(F,m.labels(m.W),strict=True):
        allpairs.remove(frozenset([u,v]))
        n1,d1=parts(u)
        n2,d2=parts(v)
        num=n1*d2-n2*d1
        if ty in 'MH':
            a,b,c=[A[k] for k in sorted((set(u)|set(v))-{-1})]
            num0=q(a,m.Z)*D(b,c,m.Z)-q(b,m.Z)*D(a,c,m.Z)+q(c,m.Z)*D(a,b,m.Z)
            x,y=[m.Z if k==-1 else A[k] for k in set(u)&set(v)]
            yes(num,f*num0*q(x,y))
        else:
            yes(num,f)
        orig=f.compose(m.s-m.k*m.t,m.t)
        assert orig.total_degree()==d and max(orig.degrees())==e
        for k,l in wt.items():
            g=orig.compose(m.s+A[k][0],m.t+A[k][1])
            assert min(sum(e) for e in g.monoms())>=l
    assert not allpairs

seen=set()
table=Counter()
roots=Counter()
diag=[]
for row in open("Erdos827FourMotion.txt"):
    a,b,*fields=row.split()
    i,j=int(a),int(b)
    assert (i,j) not in seen
    seen.add((i,j))
    if m.kind(i,j)=="ban":
        assert fields==['ban']
        table['ban']+=1
        continue
    seed,h,wx,num,pairs=fields
    X=[(int(h),int(t)) for t in wx.split(',')]
    assert m.samples(i,j,int(seed))==X
    branches=[ast.literal_eval(w) for w in pairs.split(';')]
    assert len(X)==len(branches)
    assert all(L==[(k,1) for k in m.expected(i,j)] for L in branches)
    assert list(map(int,num.split(',')))==list(map(len,branches))
    n=len(branches[0])
    table[n]+=1
    roots[n]+=len(X)
    if n==1:diag.append((i,j))
    if n==4:
        A,F=m.getbase(i,int(seed))
        Y=tuple((a+b-c)%m.p for c,a,b in zip(*A[:3]))
        assert Y not in A+X
        for t in ((0,1,3),(0,2,4)):
            assert not m.validate([A[r] for r in t]+[Y])
        print("Excluded intersection",i,Y,m.proj(Y))
assert seen=={(i,j) for i in m.ep.valid if i!=23 for j in range(39)}
for i in sorted({i for i,j in seen}):crosscheck(i)
assert table==Counter({'ban':38,0:660,1:38,2:1,3:2,4:2})
assert roots==Counter({0:1233,1:76,2:1,3:2,4:4})
print("19 x 39 raw radius identities and local orders verified")
print("Cases",table)
print("All residue roots",roots)
print("Antipodal pairs",diag)

