"""Check every row of the single observation certificate using exact arithmetic."""
import sys
from pathlib import Path
from Erdos827OnePassive import *
from collections import Counter
def special(m,T,c,j):
    if m==(0,7) and (T,c,j) in [((0,1,2),2,0),((0,1,2),2,20),((0,1,2),2,29),((0,2,4),0,29)]:return True
    if m==(0,22) and (T,c,j)==((0,1,3),3,14):return True
    uv=data(m)[0]
    if c not in uv or not any(set(T)<=set(a+b) and set(a)&set(b)==uv for a,b in zmarks(m)):return False
    typ,_,_,xs,ys=prep(m,T,c,j)[1]
    if typ=='H' and set(xs)^set(ys)==set(T)-{c} and set(xs)&set(ys)=={-1,*(uv-{c})}:return True
    return m in [(0,20),(0,18),(0,22)] and (T,c,j) in [((1,3,4),1,13),((1,3,4),1,14)]
def audit(cert,deep,second=False):
    ep.relation=lambda P:eqtable(P)
    if second:
        import Erdos827PassiveMore as more
        more.extend()
        more.cover()
    else:check_cover()
    pairs=Counter()
    tags=Counter()
    degrees=Counter()
    cases=Counter()
    for i,m in enumerate(M):
        if second!=(i>=6):continue
        print('type',i,m,'irreducible at seed, degree',(more.more_degree(m) if second else degree_check(m)),flush=True)
        for T,c in reps0(m):
            for j in range(39):
                tag,rec=prep(m,T,c,j)
                cases[tag]+=1
                if tag!='use':continue
                a,b,l,*rules=cert.pop((i,T,c,j))
                A=points(m,a)[b]
                L=peers(m,T,c,j)
                tag,F=pull(A,m,T,c,j)
                N,D=circle(A,T,c)
                assert tag=='use' and F.degree()==l and F.gcd(D).degree()==0
                degrees[l]+=1
                roots=sorted((int(z),e)for z,e in F.roots())
                assert sum(e for z,e in roots)==l
                if special(m,T,c,j):
                    v,w=sorted(set(T)-{c})
                    x=tuple((f+h-o)%p for f,h,o in zip(A[v],A[w],A[c]))
                    assert D(x[0]) and int(N(x[0])/D(x[0]))==x[1]
                    # Remove precisely one guaranteed copy, regardless of residue multiplicity.
                    F,r=divmod(F,nmod_poly([-x[0],1],p))
                    assert not r
                    tags['forbidden']+=1
                for (z,e),rule in zip(roots,rules,strict=True):
                    if F(z):
                        assert rule=='forbidden'
                        continue
                    B=A+[(z,int(N(z)/D(z)))]
                    assert len(set(map(proj,B)))==6
                    if rule=='transitive':
                        assert not forced(L,B)
                        tags[rule]+=1
                        continue
                    assert forced(L,B)
                    if rule=='joint':
                        assert joint(L,B)==2
                        tags[rule]+=1
                        continue
                    W,num=rule.split('=')
                    W=tuple(map(int,W))
                    assert len(W)==4 and tuple(sorted(set(W)))==W
                    assert int(num)<=6
                    if deep:
                        rr=rows(L,B)
                        assert W in rr
                        ver=runseed(B,rr,W,False,reduced(B,rr))
                        assert ver and ver[0]==int(num),(m,T,c,j,z,num,ver)
                    pairs[int(num)]+=1
    assert not cert
    print('opposite-window labels',sorted(cases.items()))
    print('residual degrees',sorted(degrees.items()))
    print('exceptional tests',sorted(tags.items()))
    print('six-anchor capacities',sorted(pairs.items()),'checked' if deep else 'stored, not replayed')
    print('all irreducible base orbits and labels covered')
def read_cert(pth):
    d={}
    for row in Path(pth).read_text().splitlines():
        i,T,c,j,a,b,l,*rules=row.split()
        key=int(i),tuple(map(int,T)),int(c),int(j)
        assert key not in d
        d[key]=[int(a),int(b),int(l),*rules]
    return d
if __name__=='__main__':
    second='--more' in sys.argv
    audit(read_cert('Erdos827ExtraPassive.txt' if second else 'Erdos827OnePassive.txt'),'--verify' in sys.argv,second)

