"""Take distinct labels around one common triangle. A fourth generic point is fixed."""
from Erdos827FourNeighbors import *
def peeled(seed,r,h,same=False):
    rr,co,G=joinrows(seed,r,h)
    ans={}
    for V,row in rr.items():
        out={}
        for e,f in row.items():
            # an additional single-person mark forces an on-axis point
            if not {5,6}<=through(e):continue
            # avoid marked four-sets inside T+r+h if the two labels differ and cannot complete K5
            if len(obase(e)[1])==2 and r//6==h//6 and r//6 not in through(e):
                if r!=h and not (typ(r)[0] and typ(h)[0]):continue
            out[e]=f
        ans[V]=out
    return ans,co,G
def clear(f):
    # primitive part in both directions
    x,y=f.degrees()
    if not x or not y:return R.constant(1)
    if x>1 or y>1:
        for j in (0,1):
            d=f.degrees()[j]
            h=nmod_poly([],p)
            v=f.to_dict()
            for l in range(d+1):
                co=nmod_poly([int(v.get((k,l)if j else(l,k),0))for k in range(1+f.degrees()[1-j])],p)
                h=h.gcd(co)
                if h.degree()==0:break
            if h.degree()>0:
                fx=poly(h,not j)
                f,v0=divmod(f,fx);assert not v0
    return f
def fixed(seed,r,h):
    rr,co,G=peeled(seed,r,h)
    uni=[nmod_poly([1],p)for u in (0,1)]
    out={}
    @cache
    def z(e):
        g=row[e]
        a=clear(g)
        q,rem=divmod(g,a)
        assert not rem
        for u in (0,1):
            cl=aspoly(q.compose(s,R.constant(7919)) if u==0 else q.compose(R.constant(919),s))
            assert cl.degree()==q.degrees()[u]
            uni[u]=sf(uni[u]*cl)
        return a
    for V,row in rr.items():
        out[V]={u:z(u)for u,f in row.items()if z(u).total_degree()}
    return out,uni
def assess(seed,r,h,full=False):
    left,uni=fixed(seed,r,h)
    if len(left)>2:
        g=getx(left,next(iter(left)),True)
        if not g:
            q=R.constant(0)
            for V,row in left.items():q=q.gcd(prod(row.values()))
            print('genuine',q.degrees(),[(v.degrees(),n)for v,n in q.factor()[1]])
        elif full:print('degrees',g.degree(),Counter(v.degree()for v,n in g.factor()[1]))
        return (len(left),[a.degree()for a in uni],g.degree())
    return (len(left),[a.degree()for a in uni])
def survey0():
    for r,h in pool0():print(r,h,assess(0,r,h),flush=True)
if __name__=='__main__':survey0()
