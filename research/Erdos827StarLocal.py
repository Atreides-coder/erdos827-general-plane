from Erdos827StarScan import *
def parts(X,E):
    g=X.root(E)
    if not g: return
    F=[X.fn(e)for e in E]
    for u,n in g.roots():
        r=nmod_poly([],p)
        for f in F:r=r.gcd(aspoly(f.compose(xx(int(u)),s)))
        assert r
        for v,k in r.roots():
            yield int(u),int(v)
def low(f,a,b):
    h=f.compose(s+a,t+b).to_dict()
    n=min(sum(q)for q in h)
    return n,nmod_poly([int(h.get((j,n-j),0))for j in range(n+1)],p)
def tangent(X,E,u,v):
    H=nmod_poly([],p);w=True;d=[]
    for e in E:
        m,g=low(X.fn(e),u,v)
        d.append(m);w&=m>g.degree()
        H=H.gcd(g)
    return int(w)+H.degree(),tuple(d)
def landscape(X,u,v):
    P=X.eval(u,v)
    x,y=P[-2:]
    if None in (x,y):
        if x==y:return '**'
        if x is None:return '*.'if y not in X.A else '*.O'
        return '.*' if x not in X.A else 'O.*'
    if x==y:return 'same' if x not in X.A else 'SOLD'
    if x in X.A or y in X.A:
        if x in X.A and y in X.A:return '2old'
        return 'old'
    D=[(i,j,l)for i,j in C(V,2)for l in(0,1)if P[i][l]==P[j][l]]
    if D:
        if D[0][:2]==(4,5):return 'xy'
        if len(D)==1:return 'z0'
        if any((4,5)==q[:2]for q in D):return '3z'
        return 'zw'
    if not validate(P):
        n=sum(int(area(*(P[i]for i in e))%p==0) for e in TT)
        if n:return 'line'+str(n)
        return 'cycle'
    C1=classify(X,x,y)
    return 'pass'if C1=='pass'else 'extra'
def investigate(i,h=0):
    X=Curve(i,h)
    Cn=defaultdict(Counter);ex={};e2={}
    for j,E in enumerate(trials(i)):
        m=0 if len(E)==3 else typ(E)[1]
        for a,b in parts(X,E):
            ty=landscape(X,a,b)
            d,o=tangent(X,E,a,b)
            Cn[ty][m+10*int(d>0)]+=1
            ex.setdefault((ty,d>0),(j,a,b,o))
            e2.setdefault(ty,set()).add((a,b))
    print('**',i)
    for ty in sorted(Cn):
        if ty=='pass':continue
        print(ty,len(e2[ty]),dict(Cn[ty]),*[ex[ty,d]for d in(0,1)if (ty,d)in ex])
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(FR)):investigate(i)

