"""Exact jet contacts and separate-fibre certificates."""
from Erdos827TailTouch import *
from Erdos827TailBase import ALS
def coeff2(B,y0=4):
    q=coefficients(B,y0) if B else []
    assert len(q)<=2
    return q+[Z0]*(2-len(q))
def evalvec(fq,al,be):
    return sum(q*(al**i)*(be**(len(fq)-1-i))for i,q in enumerate(fq))
def nextjet(J,E,key,m,n):
    # one additional infinitely-near point at a rational direction
    if m>n:E=E[::-1];m,n=n,m
    f,g=[J.terms(e,key,z)for e,z in zip(E,(m,n))]
    if m==1:
        if not any(f):return False
        al,be=f[0],-f[1]
    elif m==n==2:
        b0,b1,b2=[f[i]*g[j]-f[j]*g[i]for i,j in C(range(3),2)]
        al,be=-b1,b2
        if not al and not be:al,be=b0,-b1
        if not al and not be:return False
    else:return False
    al,be=primitive_vector([al,be])
    if any(evalvec(q,al,be)for q in (f,g)):return False
    def deriv(q):
        if be:return evalvec([i*r for i,r in enumerate(q)if i],al,be)
        return evalvec([(len(q)-1-i)*r for i,r in enumerate(q[:-1])],al,be)
    u0,v0=deriv(f),deriv(g)
    d0,e0=[evalvec(J.terms(e,key,z+1),al,be)for e,z in zip(E,(m,n))]
    return not u0*e0+v0*d0
def exists2(A,B,F,G=Z0):
    assert A.degrees()[3]==B.degrees()[4]==2
    n0,n1,n2=coefficients(B,4)
    a0,a1=coeff2(F);b0,b1=coeff2(G)
    return all(not direction(r,3,A)for r in (a0*b1-a1*b0,n0*a1*a1-n1*a0*a1+n2*a0*a0,n0*b1*b1-n1*b0*b1+n2*b0*b0))
def pairpole(J,E):
    key='pole','pole'
    ax=J.axis(key)
    if not all(q.degrees()[k+3]==2 for k,q in enumerate(ax)):return False
    f,g=[primitive_vector(J.terms(e,key,2))for e in E]
    if f[1]or g[1]:return False
    det=reducejet(f[0]*g[2]-f[2]*g[0],ax)
    return exists2(*ax,det)
class Additional(Extra):
    def __init__(self,i,B=None):
        super().__init__(i,B);self.biv={};self.jj={};self.sample0={}
        self.ccs={};self.recs={}
    def addboth(self,E,ab,q,rule):
        for l,k in enumerate(ab):
            assert self.unspent(l,E,k)>=q,(self.i,E,ab,q,self.unspent(l,E,k))
            self.new[l,E][k]+=q
        self.info[rule,q]+=1
    def stronger(self,E):
        for ab,c0 in self.H.get(E,{}).items():
            m,n,d=c0
            if any(self.unspent(l,E,k)<=0 for l,k in enumerate(ab)):continue
            if ab==('pole','pole') and c0==(2,2,0):
                if all(self.unspent(l,E,'pole')>=2 for l in (0,1))and pairpole(self,E):
                    self.addboth(E,ab,2,'pole')
                continue
            if d!=1 or max(m,n)!=2:continue
            if any(degq(self.i,l,k)!=1 for l,k in enumerate(ab)):continue
            if wt(self,E,ab,c0)!=m*n+d:continue
            if nextjet(self,E,ab,m,n):
                self.addboth(E,ab,1,'second')
    def rect(self,e,ab):
        k=e,ab
        if k not in self.biv:
            g=reducejet(self.equation(e),self.axis(ab))
            if g:g=g//cut(g,3).gcd(cut(g,4))
            self.biv[k]=g
        return self.biv[k]
    def join(self,E):
        use0=[[a for a in self.S[l,E]if self.unspent(l,E,a)>0 and degq(self.i,l,a)==2]for l in(0,1)]
        for a,b in product(*use0):
            ab=a,b
            if ab in self.H.get(E,{})or self.diag.get(a)==b:continue
            if min(self.unspent(l,E,v)for l,v in enumerate(ab))<1:continue
            if self.tryjoin(E,ab):
                self.addboth(E,ab,1,'cross')
    def tryjoin(self,E,ab):
        if (E,ab)in self.jj:return self.jj[E,ab]
        X=base(self.i)
        f,g=[X.fn(e) for e in E]
        A,B=[axes(X,l)[k] for l,k in enumerate(ab)]
        # Necessary pilot, safe to use false negatives only.
        if A.roots():
            x0=int(A.roots()[0][0]);w=B
            for v0 in (f,g):w=w.gcd(aspoly(v0.compose(xx(x0),s)))
            if not w.degree():return False
        value=exists2(*self.axis(ab),*[self.rect(e,ab)for e in E])
        self.jj[E,ab]=value
        return value
    def active(self,l,E,k):
        u0={a[1-l]for a in self.H.get(E,{})if a[l]==k}
        for pair in self.diag.items():
            if pair[l]==k:u0.add(pair[1-l])
        for e0,ab in self.jj:
            if e0==E and ab[l]==k and self.jj[e0,ab]:u0.add(ab[1-l])
        return u0
    def gridpaid(self,l,E,tag):
        return sum((m*n+r)*degq(self.i,1-l,a[1-l]) for a,(m,n,r)in self.H.get(E,{}).items()if a[l]==tag)
    def cc0(self,ij):
        if ij not in self.ccs:
            q=cc(self.P,ij+YX)
            assert q
            q=q//cut(q,3);q=q//cut(q,4);self.ccs[ij]=q
        return self.ccs[ij]
    def finite_sample(self,l,tag):
        if (l,tag)in self.sample0:return self.sample0[l,tag]
        for z in range(24):
            X=attempt(self.i,z)
            if not safe(X):continue
            a=axes(X,l)[tag]
            for r0,m0 in a.roots():
                r=int(r0)
                a,b=X.par[l];D=int(b(r,r))
                if not D:continue
                n0=int(a(r,r))*pow(D,-1,p)%p
                value=X,r,n0
                self.sample0[l,tag]=value;return value
        return
    def ccprove(self,E,l,tag,ij):
        sample=self.finite_sample(l,tag)
        if not sample:return 0
        X,r,x0=sample
        B=self.gr[l][tag];g=self.cc0(ij);j=4-l
        d=g.degrees()[j]
        if not d:return 0
        v=xx(x0)
        def sp(g):
            return aspoly(ALS.from_dict({m:int(c)%p for m,c in g.terms()}).compose(
                *(xx(k)for k in X.seed),*((s,v)if l else(v,s))))
        G=sp(g)
        if G.degree()!=d:return 0
        # All charged fibre positions are disjoint, verified by the univariate resultants.
        for k in self.active(l,E,tag):
            if k=='inf':continue
            z=sp(self.gr[1-l][k])
            if z.degree()!=degq(self.i,1-l,k)or G.gcd(z).degree():return 0
        for e in E:
            k0=e,l,tag,ij
            if k0 not in self.recs:
                A0=self.equation(e)
                if sp(A0)%G:self.recs[k0]=False
                else:
                    # C has full degree at this specialization, so pseudo-division preserves zero in the field.
                    y0=self.restriction(e,l,tag)
                    b0=direction(g,l+3,B)
                    if b0:b0=b0//cut(b0,3).gcd(cut(b0,4))
                    self.recs[k0]=not direction(direction(y0,j,b0),l+3,B)
            if not self.recs[k0]:return 0
        return d
    def cctry(self,E):
        for l in (0,1):
            for tag in self.S[l,E]:
                m=self.unspent(l,E,tag)
                if m<1 or degq(self.i,l,tag)<2:continue
                if self.B.get((l,E),{}).get(tag,0)>self.gridpaid(l,E,tag):continue
                for ij in C(D,2):
                    q=self.ccprove(E,l,tag,ij)
                    if q:
                        assert q<=m
                        self.new[l,E][tag]+=q;self.info['cc',q]+=1;break
    def enrich(self,E):
        if (0,E)not in self.S or(1,E)not in self.S:return
        self.increase(E)
        self.stronger(E);self.join(E);self.cctry(E)
def showextra(i,lim=1000,n=15):
    tm=perf_counter();J=Additional(i)
    todo=[(j,E)for j,E in misses(i)if closure0(i,E)[0]=='pass'][:lim]
    for j,E in todo:J.enrich(E)
    B=J.combined();deficit(i,J.S,B)
    gaps=[]
    for j,E in todo:
        if (0,E)not in J.S or(1,E)not in J.S:continue
        r=[{tag:J.unspent(l,E,tag)for tag in J.S[l,E]if J.unspent(l,E,tag)}for l in (0,1)]
        if any(r):gaps.append((j,show(E),r))
    print('enrich',i,len(todo),len(gaps),dict(J.info),round(perf_counter()-tm,2),flush=True)
    for q in gaps[:n]:print(q,flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):showextra(i)

