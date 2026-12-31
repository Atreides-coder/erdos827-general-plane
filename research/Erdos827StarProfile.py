from Erdos827StarAxes import *
def extra(E):
    if len(E)==2 and typ(E)[1]==2:
        if obase(E[0])[0]==obase(E[1])[0]:return True
    return False
def catalog(i):
    return [(j,e)for j,e in enumerate(trials(i))if not extra(e)]
def split0(t):
    z=0
    if not t:return -1
    while t[0]==0:t=t//ur([0,1]);z+=1
    return z
def order(g,u):
    z=0
    while g and not g%u:z+=1;g=g//u
    return z
def fq(e,s0,v0):
    return int(e(s0,v0))
def prefix(x):
    if x is None:return '?'
    if x in ('zero','inf','ort','0','1','2','pole'):return x
    return x[:2] if x[:1]in ('z','w','r')else x[:1]
def validtrial(X):
    G=[grids(X,l)for l in (0,1)]
    for g0,gr in zip([grid(X.i,l)for l in (0,1)],G):
        h=ur([1])
        for tag,r0 in gr.items():
            if r0.degree()!=(1 if g0[tag]is None else g0[tag].degrees()[3 if g0==grid(X.i,0) else 4]):return False
            h*=r0
        if h.gcd(h.derivative()).degree():return False
    return True
def findsplit(i,only=('pole','w3','z3'),start=0):
    for n in range(start,20000):
        X=Affine(i,n)
        if all(u0.degree()==len(u0.roots())for l in (0,1)for k,u0 in grids(X,l).items()if k in only) and validtrial(X):return X
def profile(i,trace=False):
    X=findsplit(i);A,B=map(lambda l:classifyAxis(X,l),(0,1))
    print('shape',i,'seed',X.n,flush=True)
    Tally=Counter();K=defaultdict(dict);D={}
    for j,E in catalog(i):
        g=X.root(E)
        if not g or g.degree()==0:continue
        for a,b in parts(X,E):
            ty=landscape(X,a,b)
            if ty=='pass':continue
            h,d=tangent(X,E,a,b)
            tag=(prefix(A.get(a)),prefix(B.get(b)),ty)
            key=(A.get(a),B.get(b))
            for e,n in zip(E,d):K[key][e]=n
            Tally[tag,h]+=1
            D.setdefault((tag,h),(j,a,b,d))
    print('pairs',len(K),'equations',sum(len(z)for z in K.values()),flush=True)
    if trace:
        for (tag,z),n in Tally.most_common():print(*tag,z,n,D[tag,z])
    return K
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):profile(i,True)

