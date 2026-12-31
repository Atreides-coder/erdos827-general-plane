"""At projective poles, first compare directions, then compare the same
scaled coordinate difference across every surviving window."""
from Erdos827Poles import *
def divp(a,b):return int(a)*pow(int(b)%p,-1,p)%p
def poleban(rr,co,A,ss,x,y,trace=False):
    zero=[set()for _ in I]
    for idx,q in [(5,x),(6,y)]:
        zero.append({h for h in range(3) if not qval(co[idx][h],q)})
        assert 2 in zero[-1] and len(zero[-1])in (1,2)
    d=nmod_poly([],p)
    active=[]
    inf=True
    for V,row in rr.items():
        f0=nmod_poly([1],p)
        n=0;forms=[]
        for E,f in row.items():
            if f(x,y):continue
            lv=poleorder(zero,E)
            l,u=low(f,x,y)
            assert lv<=l,(lv,l,E)
            if l>lv:break
            f0=f0*u;n+=l
            forms.append((E,u))
        else:
            active.append((V,forms))
            d=d.gcd(f0)
            inf &= f0.degree()<n
            if d.degree()==0 and not inf:return True
    if inf or not d or not d(0):return False
    opts={}
    for a in (0,1):
        if a in zero[5]or a in zero[6]:continue
        def residue(j,b):
            return divp(qval(co[j][b],(x,y)[j-5]),univar(co[j][2],bool(j-5)).derivative()((x,y)[j-5]))
        k0=divp(residue(5,a),residue(6,a))
        if d(k0):continue
        if k0 in opts:return False
        opts[k0]=a
    v=d
    for k0 in opts:
        while not v(k0):v=v//nmod_poly([-k0,1],p)
    if v.degree()>0:
        if trace:print('unexpected slopes',v.factor())
        return False
    for k0,a in opts.items():
        # a is the coordinate with asymptotically equal large values
        b=1-a
        H=[j for j in (5,6)if ss[j-5].ty=='H']
        me={j:ss[j-5][0] for j in (5,6) if j not in H}
        w={j:divp(qval(co[j][b],(x,y)[j-5]),qval(co[j][a],(x,y)[j-5])) if j in H else None for j in (5,6)}
        for j in me:
            D=univar(co[j][2],bool(j-5))
            W=univar(co[j][b],bool(j-5))
            w[j]=divp(W.derivative()((x,y)[j-5]),D.derivative()((x,y)[j-5]))
            if any(P[b]==w[j] for P in A):return False
        # RR(XYi) ~ common unit times prod(w_j - w_i) over circular poles
        if len(H)!=1 and w[5]==w[6]:return False
        def ratio(e):
            T,U=e
            if {5,6}<=set(U):T,U=U,T
            if not {5,6}<=set(T) or {5,6}<=set(U):return None
            i,=set(T)-{5,6}
            if max(U)<5:target=RR(*(A[j]for j in U))
            else:
                j=max(U)
                if j in H:return None
                r,h,_=U
                target=divp(sq(A[r],A[h])*(w[j]-A[r][b])*(w[j]-A[h][b]),(A[r][b]-A[h][b])**2)
            return divp(target,prod(w[j]-A[i][b]for j in me))
        S0=None
        for V,forms in active:
            cur={ratio(E)for E,q in forms if not q(k0)}
            if trace:print('slope',k0,'row',V,cur)
            if None in cur:continue
            S0=cur if S0 is None else S0&cur
            if not S0:break
        if S0!=set():return False
    return True
def test(i,r,h,trace=False):
    rr,co,F,A,ss=prepare(i,r,h)
    oo=[univar(q[2],bool(k)).roots()for k,q in enumerate(co[5:])]
    assert all(len(q)==2 for q in oo)
    return [(int(x),int(y))for (x,n),(y,l)in product(*oo)if not poleban(rr,co,A,ss,int(x),int(y),trace)]
if __name__=='__main__':
    if len(sys.argv)>2:print(test(*map(int,sys.argv[1:]),trace=True))
    else:
        i=int(sys.argv[1])
        for r,h in C(range(len(info0(i)[1])),2):
            q=test(i,r,h)
            if q:print(r,h,q,flush=True)

