"""Extension of the twelve residual right-triangle pairs to an eighth point.
Read Erdos827-交三全标记与八点连通四枚.md for the reduction and the lifting proof.
Python 3.10+, python-flint 0.9, Singular. Run with assertions on.
"""
from tempfile import TemporaryDirectory
import Erdos827RightCheck as rc
from flint import nmod_poly as M, nmod_mpoly_ctx, fq_default_ctx, fq_default_poly_ctx
from itertools import combinations as C
from pathlib import Path
from functools import cache

if not __debug__: raise RuntimeError("Assertions required")

def build(P,p):
    F=nmod_mpoly_ctx.get(('X','Y','Z'),p)
    X,Y,Z=F.gens()
    xy=[(X-x*Z,Y-y*Z) for x,y in P]
    V=range(len(P))  # Also used for five anchors by Erdos827MovingLocus.py.
    def uv(i,j):return P[i][0]-P[j][0],P[i][1]-P[j][1]
    def z(i,j):
        a,b=uv(i,j)
        return a*pow(b,-1,p)%p
    def r(i,j,k):
        a,b=uv(i,j);u,v=uv(i,k);c,d=uv(j,k)
        return -a*b*c*d*u*v*pow((a*v-b*u)**2,-1,p)%p
    R={t:r(*t) for t in C(V,3)}
    W=[w for w in C(V,4) if len({R[t] for t in C(w,3)})==4]
    assert all(R.values())
    def ND(i,j):
        a,b=xy[i];c,d=xy[j]
        u,v=uv(i,j)
        return -a*b*c*d*(u*v%p),((b*u-a*v))**2
    D={e:ND(*e) for e in C(V,2)}
    con={};old={};eq={};RWS={}
    for w in W:
        row=[]
        for T in C(w,3):
            for i in T:
                j,k=sorted(set(T)-{i})
                a,b=xy[j];c,d=xy[k]
                h=z(i,j)*z(i,k)%p
                F=a*c-b*d*h
                f=(0,i,j,k)
                con[f]=F
                row.append(f)
                h=z(i,k)*pow(z(i,j),-1,p)%p
                G=a*d-b*c*h
                g=(1,i,j,k)
                con[g]=G
                row.append(g)
            q,=set(w)-set(T)
            for i in T:
                e=tuple(sorted((q,i)))
                n,d=D[e]
                f=(2,*e,*T)
                old[f]=n-(d*Z**2)*R[T]
                row.append(f)
        for i in w[1:]:
            e=(w[0],i)
            h=tuple(sorted(set(w)-set(e)))
            n,d=D[e];m,b=D[h]
            f=(3,*e,*h)
            eq[f]=n*b-m*d
            row.append(f)
        assert len(set(row))==39
        RWS[w]=row
    return R,con,old,eq,RWS
def boundary(P,p,D,RWS):
    # Homogeneous terms that vanish universally below the indicated order.
    def jet(typ,e,f):
        if typ==1:
            return (0,1,2,2)[f[0]]
        if typ==2:return 0
        if f[0]==0:return int(e in f[1:])
        if f[0]==1:return int(e in f[2:])
        if f[0]==2:return 2*int(e in f[1:3])
        assert e in f[1:]
        return 2
    tests=[]
    for i,j in P:tests.append((0,len(tests),(i,j,1),(0,1)))
    tests.extend([(1,None,(1,0,0),(1,2)),(1,None,(0,1,0),(0,2))])
    # infinity with both coordinates nonzero: evaluate at x=1,y=t
    tests.append((2,None,(1,0,0),(1,2)))
    for typ,e,base,axes in tests:
        F=nmod_mpoly_ctx.get(('a','b'),p)
        A,B=F.gens()
        coords=[F.constant(x) for x in base]
        coords[axes[0]]+=A;coords[axes[1]]+=B
        def poly(f):
            G=D[f].compose(*coords).to_dict()
            if typ==2:
                return M([int(G.get((i,0),0)) for i in range(7)],p),0
            d=jet(typ,e,f)
            assert all(sum(k)>=d for k in G)
            H=M([int(G.get((d-i,i),0)) for i in range(d+1)],p)
            return H,int(H.degree()<d)
        g=M([],p);inf=typ!=2
        for w,row in RWS.items():
            if typ==0 and e not in w:continue
            h=M([1],p);low=False
            for f in row:
                a,b=poly(f)
                h*=a
                low|=b
                if not h:break
            g=g.gcd(h);inf &= low
            if typ==2 and g:
                while not g[0]:g=g//M([0,1],p)
            if not inf and g.degree()==0:break
        assert not inf and g.degree()==0,(typ,e,inf,g)


def finite(P,p,con,old,eq,rws,R):
    polys={f:[(tuple(k),int(v)) for k,v in G.to_dict().items()] for f,G in (con|old|eq).items()}
    # Test all finite, non-old reductions on a single rational chart.
    def visit(seed,x,y,z,rows):
        zero=x*0; one=zero+1
        assert z
        @cache
        def mon(i,j,k):return x**i*y**j*z**k
        @cache
        def calc(f):return sum((mon(*k)*v for k,v in polys[f]),zero)
        assert not calc(seed)
        g=zero
        for w,row in rows.items():
            if seed in row:continue
            prod=one
            for f in row:
                H=calc(f)
                if not H:prod=zero;break
                prod*=H
            if not prod:continue
            if not g:
                g=prod
                bad=z
                for a,b in P:
                    bad*=(x-z*a).gcd(y-z*b)
                while True:
                    h=g.gcd(bad)
                    if h.degree()==0:break
                    g=g//h
            else:g=g.gcd(prod)
            if g.degree()==0:return True
        return False
    t=M([0,1],p);one=M([1],p)
    bad=[]
    # Both slope charts, including any entire line component.
    for seed,G in con.items():
        j=seed[2]
        a,b=P[j]
        assert G(a,b,1)==0
        for rev in [0,1]:
            u,v=(t,one) if rev else (one,t)
            L=u*int(G.derivative(0)(a,b,1))+v*int(G.derivative(1)(a,b,1))
            Q=sum((u**i*v**j*coeff for (i,j,k),coeff in polys[seed] if not k),t*0)
            assert Q
            if L:
                if not visit(seed,Q*a-L*u,Q*b-L*v,Q,rws):bad.append((seed,rev,'main'))
            H=Q.gcd(L)
            for y0,e in H.roots():
                if not visit(seed,t*int(u(y0))+a,t*int(v(y0))+b,one,rws):bad.append((seed,rev,'line'))
            assert sum(e for _,e in H.roots())==H.degree()
    assert not bad,bad[:4]
    bad=[]
    # Remaining seeds are a new triangle hitting an old radius.
    rows={w:[f for f in row if f[0]>=2] for w,row in rws.items()}
    F=fq_default_ctx(p,2)
    POL=fq_default_poly_ctx(F);T=POL.gen()
    for seed in old:
        _,i,j,*r=seed
        rho=R[tuple(r)]
        a,b=P[i];c,d=P[j]
        H=F((1-4*rho*pow((a-c)*(b-d),-1,p))%p).sqrt()
        for sig in [1,-1]:
            L=(F(1)+sig*H)/2
            x=(T+(F(a)+L*(c-a)))*T
            y=T*(F(b)+(1-L)*(d-b))+rho
            if not visit(seed,x,y,T,rows):bad.append((seed,sig))
    assert not bad,bad[:4]

def rebuild(n):
    # Rebuild the forced right-triangle chart, compare regular ideal relations.
    m=rc.m
    table,N,v=m.P[n]
    G=m.l.base(n,N,v)[0]
    triangle=(0,3,4) if n==2 else (0,1,4)
    code=m.l.graph(G,v,triangle)
    out=m.l.run(code+m.l.RIGHT).splitlines()
    assert out[:3]==['5','6','t+1'] and out[7:]==['w+1']
    rows=out[3:7]
    assert m.l.run(code+'ideal L='+','.join(rows)+'; reduce(L,h);').splitlines()==[
        f'_[{i}]=0' for i in range(1,5)]
    (m.base/f'ff{n}').write_text('\n'.join(rows))

def main():
    with TemporaryDirectory() as tmp:
        rc.m.base=Path(tmp)
        for n in [2,7]:
            rebuild(n)
        rc.r.same()
        for n in [2,7]:
            keys=[k for k in rc.r.compute(n) if len(k)>25]
            assert len(keys)==6
            for k in keys:
                for alternate in [False,True]:
                    p,h,out=rc.find(n,k,alternate)
                    assert len(out)==1
                    F,a,G,b=rc.sample(n,p,h)
                    Z=rc.point(a,b,*out[0])
                    assert not any(rc.geom(Z))
                    P=[tuple(map(int,row)) for row in Z]
                    R,con,old,eq,rws=build(P,p)
                    assert len(rws)==(24 if n==2 else 22)
                    assert len(con)==204 and len(old)==12*len(rws)
                    boundary(P,p,con|old|eq,rws)
                    finite(P,p,con,old,eq,rws,R)
                    print(n,len(k)-1,p,h,*out[0],len(rws),len(con),len(old),'PASS',flush=True)
    print('All twelve residual seven-point models excluded twice.')

if __name__=='__main__':
    main()
