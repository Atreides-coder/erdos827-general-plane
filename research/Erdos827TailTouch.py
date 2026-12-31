"""Additional intersection multiplicities, proved over the old function field."""
from Erdos827TailProbe import *
from Erdos827TailLogic import closure0
def minus0(n):
    return 0 if not n else n
def normalX(vec0,A):
    ds=[max(0,q.degrees()[3]-A.degrees()[3]+1) if q else 0 for q in vec0]
    mx=max(ds)
    L=coefficients(A,3)[-1]
    if L.is_constant()and abs(int(L.leading_coefficient()))==1 and A.degrees()[3]==1:
        if int(L.leading_coefficient())<0:L=-L;A=-A
    return primitive_vector([direction(q,3,A)*L**(mx-n)for q,n in zip(vec0,ds)])
def istangent(first,second,A):
    a,b=first,second
    m=len(a)-1;n=len(b)-1
    if m>n:return istangent(b,a,A)
    if m*n==0:return 0
    if not any(a)or not any(b):return m
    if m==1:
        return int(not direction(sum(v*(-a[0])**j*a[1]**(n-j)for j,v in enumerate(b)),3,A))
    assert m==n==2
    f,g,h0=normalX([a[i]*b[j]-a[j]*b[i]for i,j in ((0,1),(0,2),(1,2))],A)
    if not (f or g or h0):return 2
    return int(not direction(g*g-f*h0,3,A))
class Extra(Fixed):
    def __init__(self,i,B=None):
        super().__init__(i)
        S,common=rawbounds(i);self.S=S;self.H=guess(i,S)
        if B is None:B=decode(i)
        self.B=B
        self.basic=diagonal(i,S,self.H,B)
        self.gap={}
        self.at={};self.prox={}
        self.diag=matches(i,0)
        self.new=defaultdict(Counter)
        self.info=Counter()
    def relative(self,e,nm):
        key=e,nm
        if key in self.prox:return self.prox[key]
        A=self.gr[0][nm];m=atsame(e);q=self.P[4]
        if m==0:
            f=form((*OLD,q,q),e)
            self.prox[key]=(int(not direction(f,3,A)),None)
        else:
            vals=[]
            for r,k in ((1,0),(0,1),(1,1))[:m+1]:
                pp=q[0]+r*q[2]*y,q[1]+k*q[2]*y,q[2]
                f=form((*OLD,q,pp),e)
                w=coefficients(f,4)if f else []
                assert not any(w[:m])
                vals.append(w[m]if m<len(w)else Z0)
            V=[vals[1],vals[0]]if m==1 else [vals[1],vals[2]-vals[1]-vals[0],vals[0]]
            self.prox[key]=(m,normalX(V,A))
        return self.prox[key]
    def diagmore(self,E):
        for k,nm in self.diag.items():
            h0=self.H.get(E,{}).get((k,nm),(0,0,0))
            m,n=h0[:2]
            z=m*n+h0[2]
            if degq(self.i,0,k)==1:
                # already paid from the full jet table at a single point
                continue
            if all(self.S[l,E].get(c,0)<=self.basic.get((l,E),{}).get(c,0)for l,c in enumerate((k,nm))):continue
            a,b=[self.relative(e,k)for e in E]
            d=a[0]*b[0]
            if not d:continue
            if a[1]is not None and b[1]is not None:
                d+=istangent(a[1],b[1],self.gr[0][k])
            old=max(z,prod(atsame(e)for e in E))
            if d<=old:continue
            self.new[0,E][k]+=d-old
            self.new[1,E][nm]+=d-old
            self.info['diag',d-old]+=1
    def restriction(self,e,l,tag):
        key=e,l,tag
        if key not in self.at:
            k=3+l;A=self.gr[l][tag];F=self.equation(e)
            f=direction(F,k,A)if A is not None else coefficients(F,k)[-1]
            if len(f)>75 and f:f=f//cut(f,3).gcd(cut(f,4))
            self.at[key]=f
        return self.at[key]
    def unspent(self,l,E,tag):
        return self.S[l,E].get(tag,0)-self.basic.get((l,E),{}).get(tag,0)-self.new[l,E][tag]
    def linear(self,E,l,tag):
        assert degq(self.i,l,tag)==1
        a,b=[self.restriction(e,l,tag)for e in E]
        g=a.gcd(b)
        assert g
        if not g.degrees()[4-l]:return 0
        # Work away from every charged grid axis. No root at infinity in this bound.
        used={row[1-l]for row in self.H.get(E,{})if row[l]==tag}
        used.update(v0 if l==0 else u0 for u0,v0 in self.diag.items()if (u0,v0)[l]==tag)
        for nm in used:
            if nm=='inf':continue
            g=drop(g,self.gr[1-l][nm])
        return g.degrees()[4-l]
    def extra1(self,E):
        for l in (0,1):
            for tag in self.S[l,E]:
                if self.unspent(l,E,tag)<=0 or degq(self.i,l,tag)!=1:continue
                # subtract any previously paid off-grid points on this projection
                paid=sum((m*n+r)*degq(self.i,1-l,key[1-l])for key,(m,n,r)in self.H.get(E,{}).items()if key[l]==tag)
                extra=max(0,self.B.get((l,E),{}).get(tag,0)-paid)
                val=self.linear(E,l,tag)
                if val>extra:
                    self.new[l,E][tag]+=val-extra
                    self.info['linear',val-extra]+=1
    def increase(self,E):
        if (0,E)not in self.S or (1,E)not in self.S:return
        self.diagmore(E)
        self.extra1(E)
    def combined(self):
        A={k:Counter(v)for k,v in self.basic.items()}
        for k,z in self.new.items():A.setdefault(k,Counter()).update(z)
        return A
def diagnostic(i,n=0):
    tm=perf_counter();J=Extra(i)
    todo=[(j,E)for j,E in misses(i)if closure0(i,E)[0]=='pass']
    for j,E in todo:
        J.increase(E)
    A=J.combined();T0,U0=deficit(i,J.S,A)
    print('new',i,len(todo),dict(J.info),round(perf_counter()-tm,2),flush=True)
    for j,E in todo[:n]:
        if (0,E)not in J.S or(1,E)not in J.S:continue
        left0=[{a:J.unspent(l,E,a)for a in J.S[l,E]if J.unspent(l,E,a)}for l in (0,1)]
        print('axes',j,show(E),left0,flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):diagnostic(i,24)

