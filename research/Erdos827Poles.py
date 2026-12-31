from Erdos827Fibre import *
def poleorder(zero,E):
    # zero[i] contains the homogeneous coordinates vanishing at (the lift of) the pole
    def v(i,j):return int(j in zero[i])
    def sd(i,j,k):return min(v(i,k)+v(j,2),v(i,2)+v(j,k))
    o,b=obase(E)
    if len(b)==2:
        i,j=o;c,d=b
        val=min(sum(sd(c,t,z)+sd(d,t,1-z)for t in (i,j))for z in (0,1))
        if o=={5,6}:
            # exchange of the two base anchors has equal leading monomials when both observers at infinity
            val=max(1,val)
        deduction=sum(len(zero[i])-1 for i in o if i in (5,6))
    else:
        def det(T):
            return min(sum(v(i,k)for k,i in enumerate(sg))for sg in permutations(T))
        def cost(T,U):
            return sum(sd(i,j,k)for i,j in C(T,2)for k in (0,1))+2*det(U)+sum(2*v(i,2)for i in set(U)-set(T))
        T,U=E
        val=min(cost(T,U),cost(U,T))
        deduction=sum(2*(len(zero[i])-1)for i in o|b if i in (5,6))
    return max(0,val-deduction)
def lowtest(rr,x,y,minorder,debug=False):
    d=nmod_poly([],p)
    inf=True
    for V,row in rr.items():
        f0=nmod_poly([1],p)
        n=0
        for E,f in row.items():
            if f(x,y):continue
            lv=minorder(E)
            l,u=low(f,x,y)
            assert lv<=l,(lv,l,E)
            if l>lv:
                if debug:print('ignored',V,E,lv,l)
                break
            f0=f0*u;n+=l
        else:
            d=d.gcd(f0)
            inf &= f0.degree()<n
            if d.degree()==0 and not inf:return True
    if debug:print('common tangent degrees',d.degree(),inf)
    return False
def polar(rr,co,x,y,debug=False):
    zero=[set()for _ in I]
    for idx,q in [(5,x),(6,y)]:
        zero.append({h for h in range(3) if not qval(co[idx][h],q)})
        assert 2 in zero[-1] and len(zero[-1])in (1,2)
    return lowtest(rr,x,y,lambda E:poleorder(zero,E),debug)
def study(i,r,h,debug=False):
    rr,co,F,A,ss=prepare(i,r,h)
    oo=[univar(q[2],bool(k)).roots()for k,q in enumerate(co[5:])]
    assert all(len(q)==2 for q in oo)
    out=[]
    for (x,n),(y,l)in product(*oo):
        if polar(rr,co,int(x),int(y),debug):continue
        inf,g=dlocal(rr,int(x),int(y))
        out.append((int(x),int(y),inf,g.degree()))
    return out
if __name__=='__main__':
    if len(sys.argv)>2:print(study(*map(int,sys.argv[1:]),debug=True))
    else:
        i=int(sys.argv[1])
        for r,h in C(range(len(info0(i)[1])),2):
            q=study(i,r,h)
            if q:print(r,h,q,flush=True)

