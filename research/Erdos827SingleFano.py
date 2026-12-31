"""Check the common seventh vertex of a partial Fano diagram and doubled Fano.
Read the four file names (two chord lists, seven-point dump, helper executable)."""
from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx
from collections import Counter,defaultdict
from functools import cache
from itertools import product
from subprocess import check_output
import sys
if not __debug__:
    raise RuntimeError("enable assertions")

p=1000003
files=sys.argv[1:3]
helper=sys.argv[4]
def swap(T):
    def m(v):
        return sum(((v>>i)&1)<<j for i,j in enumerate((1,0,2,3,5,4,6)))
    return tuple(sorted(tuple(sorted((m(a),m(b)))) for a,b in T))
def key(T):
    return tuple(sorted({(a,b) for a,b in T if (a|b)<64}))
def key6(T):
    return frozenset((a,b) for a,b in T if not (a|b)&16)
def check7():
    full={25,42,76,52,82,97}
    cnt=Counter()
    D=defaultdict(set)
    large=set()
    zero=set()
    n=0
    for line in open(sys.argv[3]):
        T=tuple(sorted(divmod(int(v),128) for v in line.split()))
        assert len(T)==21
        n+=1
        marks={(a|b) for a,b in T if (a|b).bit_count()==4}
        eq={b for a,b in T if a==7}
        if not marks:
            assert eq==full
            zero.add(key6(T))
        if len(marks)>=2:
            large.add(key6(T))
        if len(marks)==1:
            assert eq<full and len(eq)==5
            miss,=full-eq
            cnt[miss]+=1
            if miss==52:
                D[key(T)].add(T)
    assert n==447 and len(large)==2 and len(zero)==1 and not large&zero
    assert cnt=={52:144,82:144,97:144}
    assert len(D)==114 and sum(map(len,D.values()))==144
    print('one mark, missing edge (bit mask)',sorted(cnt.items()))
    print('zero mark and 2+ marks have disjoint common six-sets')
    return D

def factors(dup):
    for i,file in enumerate(files):
        for line in open(file):
            f,q,r,*e=line.split()
            if int(q)!=(9 if dup else 10) or int(r)!=7:
                continue
            e=list(map(int,e))
            s=tuple(sorted(tuple(sorted(t)) for t in zip(e[::2],e[1::2])))
            yield i,f,s

@cache
def field(f):
    M=fmpz_mod_poly_ctx(p)
    assert f[-1]==1
    if f==(1,):
        F=fq_default_ctx(p,1);return F,fq_default_poly_ctx(F),None
    if len(f)==2:
        F=fq_default_ctx(p,1);return F,fq_default_poly_ctx(F),F(-f[0])
    F=fq_default_ctx(modulus=M(list(f)))
    return F,fq_default_poly_ctx(F),F.gen()

def solve(dup,D):
    zap={(7,25),(7,41),(25,41)} if dup else {(7,25),(7,42),(25,42)}
    assert all(zap<set(s) for s in D)
    data=''.join(f'{a} {b}\n' for a,b in sorted({(a,b) for s in D for a,b in s if (a,b) not in zap}))
    R={}
    for line in check_output([helper]+(['duplicate'] if dup else []),input=data,text=True).splitlines():
        i,j,a,b,n,m,*c=map(int,line.split())
        assert len(c)==(n+1)*(m+1)
        R[i,j,a,b]=[tuple(c[h::m+1]) for h in range(m+1)]
    @cache
    def pv(f,i,j,a,b):
        F,H,x=field(f)
        def ev(v):
            if x is None:return F(v[-1])
            y=F(0)
            for c in v[::-1]:y=y*x+c
            return y
        v=[ev(a) for a in R[i,j,a,b]]
        return H(v),v[-1].is_zero()
    surv=Counter();hits=Counter();dt=Counter()
    for i,f,s in factors(dup):
        if s not in D:continue
        assert f!='_' and f.endswith('._')
        f=tuple(map(int,f[:-2].split('.')))
        dt[len(f)-1]+=1
        for j in ((1-i,) if dup else (0,1)):
            F,H,_=field(f)
            g=H.zero();inf=True
            for a,b in set(s)-zap:
                h,z=pv(f,i,j,a,b)
                inf &= z;g=g.gcd(h)
            if not inf and g.degree()==0:continue
            hits[s]+=1
            for k,l in product(((0,1) if dup else (0,)),(0,1)):
                h,z=pv(f,i,j,-2,l)
                d=g.gcd(h);hi=inf and z
                if dup:
                    h2,z2=pv(f,i,j,-1,k)
                    d=d.gcd(h2);hi &= z2
                if not hi and d.degree()==0:continue
                surv[s]+=1
                if dup:
                    # All surviving X,Y reduce to the same old endpoint 0
                    # or to the stated second circle intersections.
                    assert not hi and d.degree()>0
                    assert f in ((411593,1),((277300,832858)[i],1))
                    A=H.gen()+F(411593)
                    B=H.gen()+F((277300,832858)[j])
                    assert (((A*B)**d.degree())%d).is_zero()
    print('duplicate' if dup else 'one mark','keys',len(D),'factors',sum(dt.values()),
          'max degree',max(dt),'initial',len(hits),'surviving',len(surv),'signed factor checks',sum(surv.values()))
    assert set(hits)==set(D)
    if not dup:
        L=set().union(*(D[s] for s in surv))
        assert len(L)==1 and all(swap(T) in D[key(swap(T))] and swap(T) not in L for T in L)
        print('one complete table, none after swapping 0,1 and 4,5')
    else:
        print('all reductions lie in two explicit pairs of positions, all 16 marker checks passed')

def double():
    D=set()
    for i,f,s in factors(True):
        assert len(s) in (4,5)
        if len(s)==4:
            # The additional mark on 1245 meets 2456 in three labels.
            assert any((a|b)==54 for a,b in s)
        else:D.add(s)
    assert len(D)==150
    solve(True,D)

solve(False,check7())
double()
