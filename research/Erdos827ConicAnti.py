from Erdos827ConicGraph import *
def antirows(i,r):
    m=M[i]
    A,K,_,_=info0(i);q,B=K[r];assert q.ty=='H'
    a,b=q.obs
    X,F=param(A,q,B,s,dirs(r))
    Y=((A[a][0]+A[b][0])*X[2]-X[0],(A[a][1]+A[b][1])*X[2]-X[1],X[2])
    co=[(R.constant(x),R.constant(y),R.constant(1))for x,y in A]+[X,Y]
    rows={}
    @cache
    def eq(E):
        return form(co,E)
    for V in C(I,3):
        U={}
        for E in C(C(V+(5,6),3),2):
            f=eq(E)
            if not f:break
            U[E]=aspoly(f)
        else:rows[V]=U
    return rows
def antidata(i,r):
    A,K,_,_=info0(i);q,B=K[r]
    row=antirows(i,r)
    zz,F=anchor(i,r)
    print(i,r,'on',q.on,'obs',q.obs,list(row))
    for a in q.obs:
        x=F[a]
        b,=set(q.obs)-{a}
        rr=[]
        for V,U in row.items():
            d=Counter()
            for E,f in U.items():
                if f(x):continue
                k=0
                while not f(x):
                    k+=1;f=f//nmod_poly([-x,1],p)
                l=vanish(M[i],(q,q),E,a,b)+sum(mass(M[i],q,j,E,h) for j,h in [(5,a),(6,b)]if j in through(E))
                assert l<=k
                d[l,k]+=1
            rr.append(dict(d))
        print('rep',a,rr)
    G=nmod_poly([],p)
    for V,U in row.items():
        G=G.gcd(prod(U.values()))
    if G:print('factors',Counter((state(i,r,key(h))[0],h.degree(),j)for h,j in G.factor()[1]))
if __name__=='__main__':
    for v in sys.argv[1:]:antidata(*map(int,v.split(',')))

