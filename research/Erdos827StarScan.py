from Erdos827StarRing import *
from Erdos827IsoCert import mask
def summary(X,d,c=0):
    if not d:return 'inf'
    def remove(d,u):
        j=0
        while not d%u:j+=1;d=d//u
        return d,j
    a,d=X.pieces(d,c)
    u=X.den[c];d,k=remove(d,u)
    return tuple(a),k,d
def classify(X,y,v):
    if y is None or v is None:return '*'
    if y in X.A or v in X.A:return 'old'
    if y==v:return 'same'
    if not validate(X.A+[y,v]):
        if sq(y,v)%p==0:return 'dist'
        return 'gp'
    G=X.A+[y,v]
    r={h:RR(*(G[x]for x in h)) for h in TT}
    J=[sum(len({r[y]for y in C(w,3)})<4 for w in C((*T,i,j),4))for i,j in C(U,2)]
    if J!=[2,2,2]:return 'k'+''.join(map(str,J))
    return 'pass'
def scan1(X,eqs,c=0):
    g=X.root(eqs,c)
    if not g:return {'inf'}
    U=[X.fn(e)for e in eqs]
    o=set()
    for h,n in g.factor()[1]:
        if h.degree()>1:
            if not X.den[c]%h:o.add('*'+str(h.degree()))
            else:o.add('ext'+str(h.degree()))
            continue
        z=int(-h[0]/h[1])
        r=nmod_poly([],p)
        for f in U:r=r.gcd(aspoly(f.compose(s,xx(z))if c else f.compose(xx(z),s)))
        if not r:o.add('line');continue
        for w,m in r.factor()[1]:
            if w.degree()>1:
                o.add('exty'+str(w.degree()));continue
            a=int(-w[0]/w[1])
            y,v=X.eval(*((a,z) if c else (z,a)))[-2:]
            o.add(classify(X,y,v))
    return o
def stats1(i):
    X=Curve(i,0); rows=trials(i)
    V=[Counter(),Counter(),Counter()]
    for e in rows:
        z=scan1(X,e)
        V[0 if len(e)==3 else typ(e)[1]].update(z)
    print(i,*(dict(r)for r in V),flush=True)
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(FR)):stats1(i)

