"""A dominant correspondence must meet a pole after saturation, not just before it."""
from Erdos827TailOld import *
def reverse(g,k):
    w=g.degrees()[k]
    return ctx.from_dict({a[:k]+(w-a[k],)+a[k+1:]:c for a,c in g.terms()})
def vals(a,k,n):
    p0=a.subs({k:0})
    assert p0
    d=cut(p0,n)
    return d,[h0 for h0,c in factors(p0//d)]
def reselim(G,L,k,n,f):
    for _ in range(5):
        g=G.subs({k:0});l=L.subs({k:0})
        if not g or not l:return
        if g%f:return g
        if l%f:return l
        c=g.gcd(l)
        g0=g//c;l0=l//c
        z=(G*l0-L*g0)
        if not z or len(z)>240000:return
        d=min(a[k]for a,_ in z.terms())
        assert d>0
        z=z//(ctx.gen(k)**d)
        if len(g)>len(l):G=z
        else:L=z
def sliceproof(J,E,k,rev,trace=False):
    n=7-k
    A,B=[J.supply(e)for e in E]
    assert not any(J.ex[e]for e in E)
    if rev:A,B=reverse(A,k),reverse(B,k)
    # Projective fibre at x=0. The point at y=infinity needs both reversed constant coefficients.
    AA,BB=reverse(A,n),reverse(B,n)
    parts=[]
    a,b=AA.subs({n:0,k:0}),BB.subs({n:0,k:0})
    if a or b:parts.append(a.gcd(b))
    else:
        r=reselim(AA,BB,k,n,ctx.gen(n))
        if r is None:return 'inf'
        parts.append(r.subs({n:0}))
    d,F=vals(A,k,n)
    e,G=vals(B,k,n)
    parts+=[d,e]
    for a,b in product(F,G):
        if a!=b:
            if a.degrees()[n]*b.degrees()[n]>18:return 'expensive'
            parts.append(result0(a,b,n))
        else:
            Z=reselim(A,B,k,n,a)
            if Z is None:return 'shared '+str(a)[:50]
            c,L=vals(Z,k,n)
            parts.append(c)
            for b0 in L:
                if a.degrees()[n]*b0.degrees()[n]>18:return 'expensive2'
                parts.append(result0(a,b0,n))
    hold=[]
    for f in parts:
        if not f:return 'zero'
        g=J.reduce_rat(f)
        if g.is_constant():continue
        q=pol0(g,J.lin)
        if q.degree()!=g.total_degree():return 'drop'
        for r,b in ((0,37),(0,41),(1,33),(1,47),(0,31),(1,61)):
            q=q.gcd(J.mod(E,r,b))
            if not q.degree():break
        if q.degree():
            for F0,c in factors(g):
                if not q.gcd(pol0(F0,J.lin)).degree():continue
                a0=['res'] if modcheck(J,E,F0) else specialist(J,E,F0)
                if a0[0]not in ('res','gcd','ban','sample','constant'):return 'pending '+str(F0)
                hold.append((str(F0),a0))
    return ['sat',k,rev,hold]
def scan(i,j):
    J=TBase(i);E=tailcases(i)[j];t0=perf_counter();z=[]
    for k,r in ((3,False),(4,False),(3,True),(4,True)):
        a=sliceproof(J,E,k,r)
        z.append(a)
        if isinstance(a,list):break
    print(i,j,z,round(perf_counter()-t0,2),flush=True)
if __name__=='__main__':
    for i in range(43):
        for j,q in dict(map(json.loads,(D0/('%02d'%i)).read_text().splitlines())).items():
            if q[0]=='no_cut'and q[1]:scan(i,j)

