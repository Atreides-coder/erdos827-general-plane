from Erdos827ConicLocal import *
def vanish(m,ss,E,a,b):
    iz=mass(m,ss[1],5,E,a) if 5 in through(E) else 0
    jz=mass(m,ss[0],6,E,b) if 6 in through(E) else 0
    g=I+(a,b)
    L=eqtable(tuple(zmarks(m)))
    P,Q=[tri(*(g[i]for i in T)) for T in E]
    obs,base=obase(E)
    if len(base)==2:
        v=sum(int(g[u]==g[t]) for u in obs for t in base)
        i,j=base
        if g[i]==g[j]:v=max(v,1)
        if len(set(P+Q))==4 and L[P]==L[Q]:v=max(v,1)
    else:
        def ar(q):return 2*(3-len(set(q)))
        def di(q):return 2*sum(x==y for x,y in C(q,2))
        v=min(ar(P)+di(Q),ar(Q)+di(P))
        if not v and L[P]==L[Q]:v=1
    return max(0,v-iz-jz)
def tangent(m,ss,rr,a,b,x,y,debug=False):
    d=nmod_poly([],p)
    inf=True
    for V,row in rr.items():
        f0=nmod_poly([1],p)
        n=0
        for E,f in row.items():
            if f(x,y):continue
            lv=vanish(m,ss,E,a,b)
            l,u=low(f,x,y)
            assert lv<=l
            if l>lv:
                if debug: print('ignored',V,E,lv,l)
                break
            f0=f0*u;n+=l
        else:
            d=d.gcd(f0)
            inf &= f0.degree()<n
            if d.degree()==0 and not inf:return True
    return False
def scan(i,r,h,sel=0,debug=False):
    m=M[i]
    A,ss,B=seed(i,r,h,sel)
    rr,coords,G=raw(A,ss,B,m=m)
    F,H=oldvals(G)
    L=[]
    for a,x in F.items():
        for b,y in H.items():
            if tangent(m,ss,rr,a,b,x,y):continue
            inf,g=dlocal(rr,x,y)
            L.append((a,b,inf,g.degree()))
            if debug:
                print('point',a,b)
                tangent(m,ss,rr,a,b,x,y,True)
    return L
if __name__=='__main__':
    for i in list(map(int,sys.argv[1:]))or range(len(M)):
        todo={}
        for r,h in C(range(len(conics(M[i]))),2):
            L=scan(i,r,h)
            if L:todo[(r,h)]=L
        print(i,len(todo),sum(map(len,todo.values())),list(todo.items())[:3],flush=True)

