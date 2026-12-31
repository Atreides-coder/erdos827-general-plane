from Erdos827ConicPair import *
def univar(u,y=False):
    assert not u or u.degrees()[int(not y)]==0
    D=u.to_dict()
    return nmod_poly([int(D.get((0,i)if y else(i,0),0))for i in range(1+int(u.total_degree()))],p)
def sf(f):
    if not f:return f
    assert f.degree()<p
    return f//f.gcd(f.derivative())
def getx(rr,V,other=False):
    # wlog distinct parameter conics
    rows=[r for v,r in rr.items() if v!=V]
    out=nmod_poly([1],p)
    for E,f in rr[V].items():
        h=nmod_poly([],p)
        if f.degrees()[1]==0:
            out=sf(out*aspoly(f));continue
        for row in rows:
            z=nmod_poly([1],p)
            for g in row.values():
                a=aspoly(f.resultant(g,1))
                if not a:z=a;break
                z=(z*a if not h else z*(a%h)%h)
                if not z:break
            h=sf(z) if not h else h.gcd(z)
            if h.degree()==0 or h and not out%h:break
        if not h:
            if other:print('all via',E,f)
            return h
        out=sf(out*h)
    return out
def atx(rr,x):
    g=nmod_poly([],p)
    for row in rr.values():
        h=nmod_poly([1],p)
        for f in row.values():
            q=aspoly(f.compose(R.constant(x),s))
            if not q:h=q;break
            h=h*q if not g else h*(q%g)%g
        if h:g=g.gcd(h)
        if g.degree()==0:break
    return sf(g)
def qval(v,x):return int(v(x,x))
def coordsat(B,x):
    a,b,d=[qval(v,x) for v in B]
    if not d:return None
    return (a*pow(d,-1,p)%p,b*pow(d,-1,p)%p)
def describe(A,Z):
    if Z in A:return 'old'+str(A.index(Z))
    if Z is None:return 'infty'
    if not gp(A+[Z]):return 'degen'
    if not validate(A+[Z]):return 'circle'
    return 'fine'
def show(i,r,h,sel=0,pick=0):
    A,ss,B=seed(i,r,h,sel)
    print(ss)
    rr,coords,G=raw(A,ss,B,m=M[i])
    V=list(rr)[pick]
    P=getx(rr,V,True)
    print('V',V,'p',P.degree(), 'fact',Counter(a.degree() for a,n in P.factor()[1]))
    count=0
    for x,n in P.roots():
        x=int(x)
        X=coordsat(coords[5],x)
        u=atx(rr,x)
        if u.degree()==0:continue
        count+=1
        print(x,describe(A,X),u.degree(),[str(f.degree())for f,n in u.factor()[1]if f.degree()>1],[(int(y),'same' if X and X==coordsat(coords[6],int(y))else describe(A,coordsat(coords[6],int(y))))for y,n in u.roots()])
    print('num',count)
if __name__=='__main__':show(*map(int,sys.argv[1:]))

