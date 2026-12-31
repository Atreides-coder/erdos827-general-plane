"""Off-product intersections on a forbidden fibre."""
from Erdos827StarCross import *
def repl(i,l,nm,Y):
    return grid(i,l)[nm]
@cache
def desk(i):
    S,H=init(i)
    X=seed0(i)
    return S,H
def nof(i,l,k,nm):
    # other axes already charged at x=nm
    return {pair[1-l]for pair in desk(i)[1].get(k,{})if pair[l]==nm}
def trueTag(i,c,tag):
    a=grid(i,c)[tag]
    assert a
    assert a.degrees()[3+c]>0
    return a
class Fiber(Jets):
    def __init__(self,i):
        super().__init__(i)
        self.at={}
        self.q={}
    def modA(self,e,l,nm):
        key=e,l,nm
        if key in self.at:return self.at[key]
        a=trueTag(self.i,l,nm)
        r=direction(self.equation(e),l+3,a)
        self.at[key]=r
        return r
    def linear(self,k,l,nm,skip=()):
        assert deg0(self.i,l,nm)==1
        a,b=[self.modA(e,l,nm) for e in k]
        g=a.gcd(b);assert g
        used=nof(self.i,l,k,nm)|set(skip)
        for tag in used:
            if tag=='inf':continue
            g=drop(g,self.gr[1-l][tag])
        return g.degrees()[4-l]
    def rect(self,e,a,b):
        key=e,a,b
        if key not in self.q:
            q=reducejet(self.equation(e),self.axis((a,b)))
            # drop content of K, no x or y
            if q:
                f=cut(q,3);h0=cut(q,4)
                q=q//f.gcd(h0)
            self.q[key]=q
        return self.q[key]
    def join(self,k,a,b):
        i=self.i
        assert b not in nof(i,0,k,a)
        ax=self.axis((a,b));A,B=ax
        assert A.degrees()[3]==B.degrees()[4]==2
        n0,n1,n2=coefficients(B,4)
        def linear(g):
            q=coefficients(g,4)if g else [Z0]
            return q+[Z0]*(2-len(q))
        (a0,a1),(b0,b1)=[linear(self.rect(e,a,b))for e in k]
        # A irreducible, y-linear remainders over K[x]/A
        return all(not direction(r,3,A)for r in (a0*b1-b0*a1,n0*a1*a1-n1*a0*a1+n2*a0*a0,n0*b1*b1-n1*b0*b1+n2*b0*b0))
    def ccfull(self,k,l,nm,ij):
        i=self.i
        A=trueTag(i,l,nm);j=4-l
        C0=reduce0(cc(self.old.P,ij+(4,5)))
        d=C0.degrees()[j]
        if not d:return 0
        # nonvanishing leading term, squarefree modulo A
        if not direction(coefficients(C0,j)[-1],3+l,A):return 0
        if d>1 and not direction(C0.discriminant(j),3+l,A):return 0
        for a in nof(i,l,k,nm):
            if a=='inf':continue
            G=trueTag(i,1-l,a)
            if not direction(C0.resultant(G,j),3+l,A):return 0
        for e in k:
            P=direction(self.modA(e,l,nm),j,C0)
            if direction(P,l+3,A):return 0
        return d
def gaps0(i,sets=False):
    unused={j0 for j0,q in gaps(i)} if sets else set()
    B=star2(i);X=seed0(i)
    good=[]
    for j,E in catalog(i):
        if not sets and ranks(i,E)!=6:continue
        a,b=rootscap(X,B,E)
        if not a.degree()or not b.degree():continue
        if not a:continue
        V0=[set(k for k in sig(X,f,m)if not k.startswith('x'))for m,f in enumerate((a,b))]
        if not any(V0):continue
        if sets and ranks(i,E)==5 and j not in unused:continue
        good.append((j,E,V0))
    return good
def extra0(i,sets=True,log0=False):
    B=star2(i);X=seed0(i)
    good=gaps0(i,sets)
    D=Fiber(i);add=defaultdict(Counter);cert=[]
    uses=set()
    def try0(k,l,nm):
        s0=l,k,nm
        if s0 in uses:return
        uses.add(s0)
        m=desk(i)[0][l,k].get(nm,0)-B.get((l,k),{}).get(nm,0)
        if not m or nm=='inf' or nm in ('pole','z3','w3'):return
        da=deg0(i,l,nm)
        if da==1:
            d=D.linear(k,l,nm)
            if d:
                add[l,k][nm]=d;cert.append(('lin',l,k,nm,d))
            return
        if da!=2:return
        # Check candidate pairs of quadratic placements
        for tt,z1 in desk(i)[0].get((1-l,k),{}).items():
            if deg0(i,1-l,tt)!=2:continue
            if not z1-B.get((1-l,k),{}).get(tt,0):continue
            if tt in nof(i,l,k,nm):continue
            if tt in ('pole','z3','w3'):continue
            ab=(nm,tt) if not l else (tt,nm)
            if D.join(k,*ab):
                add[l,k][nm]+=1;cert.append(('link',l,k,nm,tt))
                if add[l,k][nm]>=m:break
        if add[l,k][nm]>=m:return
        for ij in C(range(4),2):
            d=D.ccfull(k,l,nm,ij)
            if d>add[l,k][nm]:
                add[l,k][nm]=d;cert.append(('cc',l,k,nm,ij,d))
                if d>=m:break
    for j,E,V0 in good:
        for k0 in C(E,2):
            k=tuple(sorted(k0))
            for l,L in enumerate(V0):
                for nm in sorted(L):
                    if (l,k)in desk(i)[0]:try0(k,l,nm)
    U={k:b.copy()for k,b in B.items()}
    for l,q in add.items():U.setdefault(l,Counter()).update(q)
    left3=[];left5=[]
    for j,E,_ in good:
        r=rootscap(X,U,E)
        if any(not q.degree()for q in r):continue
        if ranks(i,E)==6:left3.append((j,sig(X,r[0],0),sig(X,r[1],1)))
        else:
            V0=[set(k for k in sig(X,f,m)if not k.startswith('x'))for m,f in enumerate(r)]
            if all(V0):left5.append((j,V0))
    print(i,len(good),len(uses),Counter(t[0]for t in cert),'left6',len(left3),left3[:7],'left5',len(left5),left5[:6],flush=True)
    return U,cert
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):extra0(i)

