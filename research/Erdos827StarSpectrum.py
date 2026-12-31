from Erdos827StarProject import *
@cache
def spectrum(seed,r,h):
    key0=(seed,r,h)
    rr,co,G=getgraph(*key0)
    a=rad(dirs0(*key0))
    return a,rr,co
def detail(seed,r,hh,dump=1):
    dlist={h:spectrum(seed,r,h) for h in hh}
    g=nmod_poly([],p)
    for a,_,_ in dlist.values():g=g.gcd(a)
    stat=Counter()
    for q,n in g.factor()[1]:
        ys=[over(rr,q)for _,rr,_ in dlist.values()]
        if any(b.degree()==0 for b in ys):continue
        if q.degree()==1:
            ar=-int(q[0])%p
            X=coordsat(dlist[hh[0]][2][5],ar)
            name=describe(base(seed),X)[0]
        else:name='ext'+str(q.degree())
        s0=[]
        for h,b in zip(hh,ys):
            if not b:s0.append('any');continue
            if q.degree()>1:s0.append(str(b.degree()));continue
            out=Counter()
            for w,nu in b.factor()[1]:
                if w.degree()>1:out['e'+str(w.degree())]+=1;continue
                Y=coordsat(dlist[h][2][6],-int(w[0])%p)
                vb=describe(base(seed),Y)
                if X is not None and Y is not None and not validate(base(seed)+[X,Y]):
                    if vb=='fine':vb='bad'
                out[vb]+=1
            s0.append(str(out))
        stat[name]+=1
        if dump:print(str(q)if q.degree()==1 else name,name,*s0)
    print(seed,r,hh,stat,flush=True)
if __name__=='__main__':detail(int(sys.argv[1]),int(sys.argv[2]),tuple(map(int,sys.argv[3:])))
