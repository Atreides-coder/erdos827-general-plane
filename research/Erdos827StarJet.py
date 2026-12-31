"""Lower bounds on local intersection lengths on the compact product of conics."""
from Erdos827StarCosts import *
from math import comb
from itertools import islice
def direction(g,i,axis):
    # pseudo-remainder with a common denominator for all coefficients
    if not g:return g
    di=g.degrees()[i];da=axis.degrees()[i]
    if di<da:return g
    lead=coefficients(axis,i)[-1]
    if lead.is_one() and next(iter(axis.monoms()))[i]==da:
        return g%axis
    var=ctx.gen(i)
    # direct use rational linear roots when leading coefficient is a unit
    if da==1 and lead.is_constant() and abs(int(lead.leading_coefficient()))==1:
        g0=axis-lead*var
        if not g0:return g.subs({i:0})
        if len(g0)<5:
            G=list(ctx.gens()); G[i]=-g0*int(lead.leading_coefficient())
            return g.compose(*G)
    a=coefficients(g,i)
    b=coefficients(axis,i)
    N=di-da+1
    Q=[O]
    for j in range(N):Q.append(Q[-1]*lead)
    # reduce from degree di to da-1. a[j] initially denominator 1
    W=[0]*len(a)
    for idx in range(di,da-1,-1):
        if not a[idx]:continue
        for r in range(da):
            if not b[r]:continue
            h0=idx-da+r
            now=W[idx]+1
            assert now>=W[h0]
            a[h0]=a[h0]*Q[now-W[h0]]-a[idx]*b[r];W[h0]=now
    return sum((a[i0]*Q[N-W[i0]]*var**i0 for i0 in range(da)),Z0)
def primitive0(g):
    if len(g)<80 or not g:return g
    B=g.to_dict()
    # no need to remove parameter content, only common integer/monomial for speed
    u0=g.term_content()
    return g//u0 if not u0.is_constant()and u0.degrees()[3:]==(0,0)else g
def reducejet(H,ax):
    for l,f in enumerate(ax):
        if f is None:continue
        H=direction(H,l+3,f)
    return H
class Jets:
    def __init__(self,i):
        self.i=i
        self.old=Exact(i)
        self.gr=[grid(i,l)for l in range(2)]
        self.deg={}
        self.clean={}
        self.memo={}
        self.rx={}
    def equation(self,E):
        if E in self.clean:return self.clean[E]
        g=self.old.poly(E)
        D=[]
        for j in (4,5):
            q=FR[self.i][j-3];d=dmax(E,j,q)
            for tag,n in corrections(self.i,E,j).items():
                if tag=='inf':continue
                g0=axiskeys(q,j)[tag]
                g,rest=divmod(g,g0**n);assert not rest
            D.append(d-sum(removals(self.i,E,j).values()))
        assert tuple(g.degrees()[3:])==tuple(D),(self.i,E,D,g.degrees())
        # remove parameter content with no danger for either direction
        if len(g)>2000:
            a=cut(g,3)
            if a.degrees()[4]==0:g=g//a
            else:g=g//a.gcd(cut(g,4))
        self.deg[E]=D
        self.clean[E]=g
        return g
    def axis(self,ab):
        def m(l,tag):
            a=self.gr[l][tag]
            return -a if a is not None and coefficients(a,l+3)[-1]==-1 else a
        return tuple(m(l,tag)for l,tag in enumerate(ab))
    def jet(self,E,ab,d1,d2):
        key=E,ab,d1,d2
        if key in self.memo:return self.memo[key]
        F=self.equation(E)
        ds=(d1,d2);ax=self.axis(ab)
        # take coefficients at infinity before any other substitution
        S=sorted(range(2),key=lambda a:(ax[a] is not None, len(ax[a])if ax[a]is not None else 0))
        for j0,l in enumerate(S):
            r0=E,l,ab[l],ds[l],bool(d1 or d2)
            if j0==0 and r0 in self.rx:F=self.rx[r0];continue
            if ax[l] is None:
                k=self.deg[E][l]-ds[l]
                F=coefficients(F,l+3)[k]if F and 0<=k<=F.degrees()[l+3]else Z0
            else:
                for n0 in range(ds[l]):F=F.derivative(l+3)//(n0+1)
                A=ax[l];L=coefficients(A,l+3)[-1]
                k0=F.degrees()[l+3] if F else 0
                F=direction(F,l+3,A)
                if F and (d1 or d2):
                    if not L.is_constant() or abs(int(L.leading_coefficient()))!=1:
                        F=F*L**(self.deg[E][l]-max(0,k0-A.degrees()[l+3]+1))
                    elif A.degrees()[l+3]>1 and int(L.leading_coefficient())!=1:
                        F=F*(-1)**max(0,k0-A.degrees()[l+3]+1)
            if j0==0:self.rx[r0]=F
        self.memo[key]=F
        return F
    def terms(self,E,ab,k):
        return [self.jet(E,ab,j,k-j)for j in range(k+1)]
    def lower(self,E,ab,m):
        for k in range(m):
            if any(self.terms(E,ab,k)):return k
        return m
    def tangent(self,E,ab,m,n,h0):
        if not h0:return 0
        a,b=[self.terms(e,ab,d)for e,d in zip(E,(m,n))]
        ax=self.axis(ab)
        if m==2 and n==1:a,b=b,a;m,n=n,m
        if max(m,n)>2:
            assert h0==1
            if m>n:a,b=b,a;m,n=n,m
            if m==1:return int(not reducejet(sum(b[i]*(-a[0])**i*a[1]**(n-i)for i in range(n+1)),ax))
            # resultant via permutation
            assert m==2 and n==3
            from itertools import permutations
            rows=[[Z0]*i+a+[Z0]*(n-i-1)for i in range(n)]+[[Z0]*i+b+[Z0]*(m-i-1)for i in range(m)]
            d=Z0
            for p0 in permutations(range(m+n)):
                s0=(-1)**sum(int(x>y)for x,y in C(p0,2))
                d+=s0*prod(row[j]for row,j in zip(rows,p0))
            return int(not reducejet(d,ax))
        assert m in (1,2)and n in (1,2)
        def det(i,j):return reducejet(a[i]*b[j]-a[j]*b[i],ax)
        if n==1:return int(not det(0,1))
        if m==1:return int(not reducejet(b[0]*a[1]**2-b[1]*a[0]*a[1]+b[2]*a[0]**2,ax))
        u0,z,m0=det(0,1),det(0,2),det(1,2)
        if not u0 and not z and not m0:return 2
        if any(f is not None and not coefficients(f,l+3)[-1].is_one() for l,f in enumerate(ax)):
            def raw(i,j):return a[i]*b[j]-a[j]*b[i]
            u0,z,m0=raw(0,1),raw(0,2),raw(1,2)
        return int(not reducejet(z*z-u0*m0,ax))
    def cert(self,pr,ab,goal,verbose=False):
        m,n,h0=goal
        m=self.lower(pr[0],ab,m)
        n=self.lower(pr[1],ab,n)
        if not m*n:return (m,n,0)
        h0=self.tangent(pr,ab,m,n,h0) if (m,n)==goal[:2] else 0
        return (m,n,h0)
def experiment(i,limit=10000):
    J=Jets(i)
    H=select(i,wanted(i))
    counts=Counter()
    bad=Counter()
    for j,(k,c)in enumerate(islice(H.items(),limit)):
        for key,r in c.items():
            c=J.cert(k,key,r)
            counts[r,c]+=1
            if c!=r:bad[key]+=1
        if j%100==99:print(i,j+1,len(J.memo),len(J.rx),sum(bad.values()),flush=True)
    print(i,'done',len(counts),'tries',sum(counts.values()),'failures',sum(bad.values()),bad.most_common(16),flush=True)
if __name__=='__main__':
    for i in sys.argv[1:]:experiment(int(i))

