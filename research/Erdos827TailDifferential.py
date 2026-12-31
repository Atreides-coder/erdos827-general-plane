"""Every common component divides every iterated tangential derivative."""
from Erdos827TailSaturation import *
from math import comb
def fastjet(A,B,k,j0):
    n=7-k
    a=coefficients(A,k)+[Z0]*j0;b=coefficients(B,k)+[Z0]*j0
    for j in range(j0):
        rest=[]
        for m in range(j0-j):
            v0=sum(((m+1-i)*a[i].derivative(n)*b[m+1-i]-(i+1)*a[i+1]*b[m-i].derivative(n)
                    for i in range(m+1)),Z0)
            rest.append(v0)
        yield rest[0]
        b=rest
def linelim(A,B,k,n,f,limit=3):
    p0=f.degrees()[n]
    for c in fastjet(A,B,k,limit):
        if not c:continue
        if f==ctx.gen(n):g=c.subs({n:0})
        else:
            g=direction(c,n,f)
            if g:
                if g.degrees()[n]==0:return g
                assert p0==2 and g.degrees()[n]==1
                return direction(f,n,g)
        if g:return g
def atzero(A,k):
    n=7-k
    m=min(q[k]+q[n] for q,c in A.terms())
    return ctx.from_dict({q[:k]+(q[k]+q[n]-m,)+q[k+1:]:c for q,c in A.terms()})
def simplecuts(A,B,k,trace=False):
    n=7-k
    d,F=vals(A,k,n);e,G=vals(B,k,n)
    parts=[d,e]
    for a,b in product(F,G):
        if a!=b:
            if a.degrees()[n]*b.degrees()[n]>18:return 'expensive'
            parts.append(result0(a,b,n))
        elif a==ctx.gen(n) and all(min(sum(t[3:]) for t,c in q.terms())>=2 for q in (A,B)):
            U,V=atzero(A,k),atzero(B,k)
            # exceptional divisor has full projected direction if at least one leading form nonzero at x=0
            vert=[q.subs({k:0,n:0})for q in (atzero(A,n),atzero(B,n))]
            if not any(vert):return 'vertical'
            parts.append(vert[0].gcd(vert[1]))
            r0=simplecuts(U,V,k,trace)
            if isinstance(r0,str):return 'exceptional-'+r0
            parts+=r0
        else:
            z=linelim(A,B,k,n,a)
            if z is None:return 'both-'+str(a)[:32]
            parts.append(z)
    return parts
def diff(J,E,k,rev=False,trace=False):
    n=7-k
    A,B=[J.supply(e)for e in E]
    assert not any(J.ex[e]for e in E)
    if rev:A,B=reverse(A,k),reverse(B,k)
    AA,BB=reverse(A,n),reverse(B,n)
    a,b=AA.subs({n:0,k:0}),BB.subs({n:0,k:0})
    if not (a or b):
        a=linelim(AA,BB,k,n,ctx.gen(n))
        if not a:return 'inf'
    parts=simplecuts(A,B,k,trace)
    if isinstance(parts,str):return parts
    parts.append(a.gcd(b))
    hold=[]
    for f in parts:
        if not f:return 'zero'
        if trace:print('item',len(f),f.total_degree(),flush=True)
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
    return ['diff',k,rev,hold]
def search0(i,j):
    J=TBase(i);E=tailcases(i)[j];tm=perf_counter()
    for k in (3,4):
        ans=diff(J,E,k)
        print('diff',i,j,k,ans,round(perf_counter()-tm,2),flush=True)
        if type(ans)==list:break
if __name__=='__main__':
    for i,j in [(12,432),(39,269),(41,505),(18,609),(35,308),(35,318)]:search0(i,j)

