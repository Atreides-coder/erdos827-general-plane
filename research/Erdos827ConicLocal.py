from Erdos827ProjPair import *
def oldvals(G):
    return [{i:int(univar(f,bool(j)).roots()[0][0])for i,f in L.items()}for j,L in enumerate(G)]
def low(f,a,b):
    g=f.compose(s+a,t+b).to_dict()
    n=min(sum(k)for k in g)
    return n,nmod_poly([int(g.get((k,n-k),0))for k in range(n+1)],p)
def dlocal(rr,a,b,debug=False):
    g=nmod_poly([],p)
    infinity=True
    for V,row in rr.items():
        h=nmod_poly([1],p)
        mult=0
        summary=[]
        for E,f in row.items():
            if f(a,b):continue
            n,u=low(f,a,b)
            summary.append((''.join(map(str,E[0]))+':'+''.join(map(str,E[1])),n,u.degree()))
            h*=u
            mult+=n
        if debug:print(V,summary)
        g=g.gcd(h)
        infinity &= h.degree()<mult
        if g.degree()==0 and not infinity and not debug:break
    return bool(infinity),g
def occ(i,r,h,sel=0,debug=None):
    A,ss,B=seed(i,r,h,sel)
    rr,coords,G=raw(A,ss,B,m=M[i])
    F,H=oldvals(G)
    info=[]
    for a,x in F.items():
        for b,y in H.items():
            if debug and debug!=(a,b):continue
            if not all(any(not f(x,y)for f in row.values())for row in rr.values()):continue
            inf,g=dlocal(rr,x,y,bool(debug))
            info.append((a,b,inf,g.degree(),g))
    print(i,r,h,ss,info,flush=True)
if __name__=='__main__':occ(*map(int,sys.argv[1:4]),debug=tuple(map(int,sys.argv[4:])))

