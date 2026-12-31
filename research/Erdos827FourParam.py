"""Five labelled points with 0123 good and exactly four marked faces.

Use .venv-827/bin/python Erdos827FourParam.py [--audit|--polynomials].
The default output is Erdos827FourParam.txt. Only python-flint is needed.
branches(i,p,seed) yields (template, degree, (u,v,s,t), [(z0,w0),...]).
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations as C, product, permutations
from random import Random
from flint import fmpz, fmpz_mpoly_ctx, nmod_poly

W = range(4)
V = set(range(5))
PS = [g+(4,) for g in permutations(W)]
PRIME = 1000003


def rename(P, g):
    return tuple(tuple(sorted(g[j] for j in P[g.index(i)])) for i in W)


def base(P):
    return tuple(tuple(sorted(V-set(p)-{i})) for i,p in enumerate(P))


def canon(P):
    return min(rename(P, g) for g in PS)


def rep(P):
    return ' '.join(str(x)+str(y) for x,y in P)


def good(P):
    if len(set(P)) < 4:
        return 'obs'
    if len(set(base(P))) < 4:
        return 'base'
    return 'ok'


counts = Counter(canon(P) for P in product(*(list(C(sorted(V-{i}),2)) for i in W)))
templates = sorted(counts)
valid = [i for i,P in enumerate(templates) if good(P)=='ok']
assert Counter(good(P) for P in counts) == {'obs':30,'base':16,'ok':20}
assert sum(counts.values()) == 1296
R = fmpz_mpoly_ctx.get(('u','v','s','t'))
u, v, s, t = R.gens()
O = R.constant(1)


def det(rows):
    if len(rows)==1:
        return rows[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
               for i,x in enumerate(rows[0]))


def strip(f, units):
    """Radical of the polynomial on the open set, up to a constant."""
    h = O
    assert f
    for r,m in f.factor()[1]:
        if str(r) not in units:
            h *= r
    return h


def make(P):
    assert P[2] is None
    z, w, d = [O-1,O,u], [O-1,O,v], [O,O,O]
    units = [s,t]
    for i,h in [(3,s),(4,t)]:
        obs = P[7-i]
        if i in obs:
            a,b = sorted(set(range(3))-set(obs))
            c, = set(obs)-{i}
            m = h*(z[a]-z[c])*(w[b]-w[c])
            n = (z[b]-z[c])*(w[a]-w[c])
        else:
            a,b = obs
            c, = set(range(3))-{a,b}
            m = (z[c]-z[a])*(z[c]-z[b])
            n = h*(w[c]-w[a])*(w[c]-w[b])
        D = h*n-m
        E = (z[b]-z[a]+h*w[a])*n-m*w[b]
        Z = z[a]*D+h*(E-w[a]*D)
        units.extend([D,n,m])
        common = Z.gcd(E).gcd(D)
        z.append(Z//common)
        w.append(E//common)
        d.append(D//common)

    def dx(i,j):
        return z[i]*d[j]-z[j]*d[i]

    def dy(i,j):
        return w[i]*d[j]-w[j]*d[i]

    def mark(a,b,c,d):
        def r(i,j):
            return dx(i,c)*dx(i,d)*dy(j,c)*dy(j,d)
        return r(a,b)-r(b,a)

    F = [mark(*sorted(V-{i}-set(obs)),*obs) if obs else None for i,obs in enumerate(P)]
    assert F[3]==F[4]==0 and F[0] and F[1]
    units.extend(d)
    units.extend(q(i,j) for q in (dx,dy) for i,j in C(range(5),2))
    units.extend(mark(*sorted(V-{2}-set(p)),*p) for p in C(sorted(V-{2}),2))
    rows = [[D*D,X*D,Y*D,X*Y,X*X,Y*Y] for X,Y,D in zip(z,w,d)]
    units.extend(det([rows[i][:k] for i in lab]) for k in (3,4) for lab in C(range(5),k))
    units.append(det([r[:3]+r[4:] for r in rows]))
    assert all(units)
    units = {str(h):h for q in units for h,mul in q.factor()[1]}
    f,g = [strip(x,units) for x in F[:2]]
    return f,g,units,z,w,d


def perm(P,g):
    Q = P+(None,)
    return tuple(tuple(sorted(g[j] for j in Q[g.index(i)]))
                 if g.index(i)!=4 else None for i in range(5))


def data(P,ij=(0,1)):
    L = sorted(V-set(ij))+list(ij)
    Q = perm(P,tuple(L.index(i) for i in range(5)))
    return make(Q)


def evpoly(h,p,U,V,S=None):
    """Evaluate at (U,V) leaving s or at (U,V,S) leaving t."""
    co = [0]*(int(h.degrees()[2 if S is None else 3])+1)
    for (i,j,k,l),a in h.terms():
        b = int(a)*pow(U,int(i),p)*pow(V,int(j),p)
        if S is None:
            assert l==0
            co[k] = (co[k]+b)%p
        else:
            co[l] = (co[l]+b*pow(S,int(k),p))%p
    return nmod_poly(co,p)


def unit_coeff(q):
    """An s,t coefficient supported on the nonzero directions of the initial triangle."""
    co = {}
    for (i,j,k,l),a in q.terms():
        co[k,l] = co.get((k,l),O-1)+a*u**i*v**j
    for kl,c in co.items():
        if all(r in (u,v,u-1,v-1,u-v) for r,m in c.factor()[1]):
            return kl,c
    raise AssertionError('no unit coefficient')


# Each ij is movable. The complementary labels followed by ij are local 0,1,2,3,4.
spec = {24:(0,2),27:(2,3),38:(2,3),39:(1,3),40:(2,3),44:(2,3),
        50:(0,2),55:(0,2),65:(0,2)}


@lru_cache(None)
def family(i):
    assert i in valid
    P = templates[i]
    ij = spec.get(i,(0,1))
    L = sorted(V-set(ij))+list(ij)
    f,g,units,z,w,d = data(P,ij)
    assert f.gcd(g)==O
    unit_coeff(f)
    for ax in (3,2):
        raw = f.resultant(g,ax)
        assert raw
        fac = [(h,m) for h,m in raw.factor()[1] if str(h) not in units]
        assert all(h.degrees()[5-ax]>0 and m==1 for h,m in fac)
        if ax==3:
            fs = sorted([h for h,m in fac],key=lambda h:h.degrees()[2])
    if i==28:
        bad = fs.pop(0)
        assert bad == u*(u-1)**2-v*(v-1)**2*s
        q = u*v*s-u*v*t-u*s+v*t
        assert str(q) in units
        assert det([[d[j],z[j],w[j]] for j in (2,3,4)])%q==0
        assert f.degrees()[3]==1 and f.derivative(3)%bad!=0 and f.resultant(q,3)%bad==0
        # Original 014 has a right angle at 4 on the surviving quadratic.
        h, = fs
        q2 = u*v*s+u*v*t-u*s-v*t
        def diff(arr,j):
            return arr[j]*d[2]-arr[2]*d[j]
        right = diff(z,3)*diff(w,4)+diff(z,4)*diff(w,3)
        assert right%q2==0 and f.derivative(3)%h!=0 and f.resultant(q2,3)%h==0
    assert len(fs)==int(i!=23)
    return L,f,g,units,z,w,d,fs


def extra_checks(A,P,p):
    """Independent direct checks on the original indices using circumradii."""
    rows = [[1,x,y,x*y,x*x,y*y] for x,y in A]
    if det([r[:3]+r[4:] for r in rows])%p==0:
        return False
    for k in (3,4):
        for lab in C(range(5),k):
            if det([rows[j][:k] for j in lab])%p==0:
                return False
    Z,Y = zip(*A)
    rr = {}
    for tr in C(range(5),3):
        num = 1
        for j,k in C(tr,2):
            num = num*(Z[j]-Z[k])*(Y[j]-Y[k])%p
        if not num:
            return False
        a = det([rows[j][:3] for j in tr])
        rr[tr] = -num*pow(a,-2,p)%p
    # Default witnesses alone give the graph's transitive closure.
    classes = {tr:tr for tr in rr}
    for i,(a,b) in enumerate(P):
        A1,A2 = tuple(sorted(V-{i,a})),tuple(sorted(V-{i,b}))
        assert rr[A1]==rr[A2]
        old,new = classes[A1],classes[A2]
        classes = {tr:new if val==old else val for tr,val in classes.items()}
    if len(set(rr.values()))!=len(set(classes.values())):
        return False
    for i in range(5):
        same = [(a,b) for a,b in C(sorted(V-{i}),2)
                if rr[tuple(sorted(V-{i,a}))]==rr[tuple(sorted(V-{i,b}))]]
        assert same==([P[i]] if i<4 else [])
    return True


def triangle_projection(A,P,tr,p):
    """Fix three labels. Differentiate the four direction equalities in the other two."""
    def log_d(a,b,l,j):
        return (int(l==a)-int(l==b))*(-1)**j*pow(A[a][j]-A[b][j],-1,p)%p
    return [[(log_d(a,c,l,j)+log_d(a,d,l,j)-log_d(b,c,l,j)-log_d(b,d,l,j))%p
             for l in sorted(V-set(tr)) for j in (0,1)]
            for (a,b),(c,d) in zip(base(P),P)]


def branches(i,p=PRIME,seed=0):
    L,f,g,units,z,w,d,fs = family(i)
    for h in fs:
        rng = Random(1729+seed)
        for j in range(100):
            U,Vv = rng.randrange(3,p),rng.randrange(3,p)
            H = evpoly(h,p,U,Vv)
            if H.degree()!=h.degrees()[2]:
                continue
            for rr,ml in sorted(H.roots(),key=lambda x:int(x[0])):
                if ml!=1:
                    continue
                S = int(rr)
                F,G = [evpoly(q,p,U,Vv,S) for q in (f,g)]
                if F.degree()!=f.degrees()[3] or G.degree()!=g.degrees()[3]:
                    continue
                J = F.gcd(G)
                if J.degree()!=1:
                    continue
                T = int(-J[0]/J[1])
                sig = U,Vv,S,T
                if any(int(k(*sig))%p==0 for k in units.values()):
                    continue
                jac = f.derivative(2)*g.derivative(3)-f.derivative(3)*g.derivative(2)
                if int(jac(*sig))%p==0:
                    continue
                def val(q,k):
                    return int(q(*sig))*pow(int(k(*sig)),-1,p)%p
                pts = [(val(z[L.index(l)],d[L.index(l)]),val(w[L.index(l)],d[L.index(l)]))
                       for l in range(5)]
                if seed==0 and p==PRIME and not extra_checks(pts,templates[i],p):
                    continue
                yield (i,int(h.degrees()[2]),sig,pts)
                break
            else:
                continue
            break
        else:
            raise ValueError(('failed to find sample',i,p,seed))


def irreducible_sample(h,p):
    rng = Random(4801)
    for j in range(300):
        U,Vv = rng.randrange(3,p),rng.randrange(3,p)
        H = evpoly(h,p,U,Vv)
        if H.degree()!=h.degrees()[2]:
            continue
        fac = H.factor()[1]
        if len(fac)==1 and fac[0][1]==1:
            # Univariate irreducibility by the degree criterion, independent of factor().
            X = nmod_poly([0,1],p)
            a = X
            for m in range(1,H.degree()//2+1):
                a = pow(a,p,H)
                assert (a-X).gcd(H).degree()==0
            return (U,Vv)
    raise ValueError('no irreducible specialization for this prime')


def gauss_mul(x,y):
    a,b = x
    c,d = y
    return (a*c-b*d,a*d+b*c)


def gauss_pow(x,n):
    r = (1,0)
    for j in range(n):
        r = gauss_mul(r,x)
    return r


def sign_sample(h):
    """Two opposite signs in exact Gaussian arithmetic, with alpha=k/8."""
    d = int(h.degrees()[2])
    rec = R.from_dict({(j,i,d-k,0):n for (i,j,k,l),n in h.terms()})
    assert rec==h or rec==-h
    m = int(rec==-h)
    for x in (2,3):
        cs = [(0,0)]*(d+1)
        for (i,j,k,l),a in h.terms():
            c = gauss_mul(gauss_pow((x,1),i),gauss_pow((x,-1),j))
            cs[k] = tuple(b+int(a)*y for b,y in zip(cs[k],c))
        ends = {}
        for k in (0,8,-8,16,-16,24,-24,40,-40,4,-4,12,-12,2,-2,1,-1,6,-6):
            rs = [0,0]
            for l,c in enumerate(cs):
                q = gauss_mul(c,gauss_mul(gauss_pow((8,k),l),gauss_pow((8,-k),d-l)))
                rs = [a+b for a,b in zip(rs,q)]
            assert rs[1-m]==0
            if rs[m]:
                ends[rs[m]>0] = (k,rs[m])
                if len(ends)==2:
                    return (x,'i' if m else 'r',ends[False],ends[True])
    raise ValueError('no sign change')


def main():
    from argparse import ArgumentParser
    arg = ArgumentParser()
    arg.add_argument('--audit',action='store_true')
    arg.add_argument('--polynomials',action='store_true')
    arg.add_argument('--prime',type=int,default=PRIME)
    arg.add_argument('--seed',type=int,default=0)
    args = arg.parse_args()
    assert fmpz(args.prime).is_prime() and fmpz(PRIME).is_prime()
    if args.audit:
        print('1296 -> 66 orbits = 30 repeated observers + 16 repeated bases + 20')
        print('template orbit observers local-order unit(s,t) degree Fp-irreducible real-signs')
    total = Counter()
    singular = []
    for i in valid:
        P = templates[i]
        L,f,g,units,z,w,d,fs = family(i)
        if args.audit:
            print(i,counts[P],rep(P),''.join(map(str,L)),unit_coeff(f)[0],end=' ')
        if args.polynomials:
            print('Template',i,'local order',L)
            for j in (3,4):
                print('local point',j,z[j],',',w[j],',',d[j])
            print('f =',f)
            print('g =',g)
            for h in fs:
                print('h =',h)
        if i==23:
            assert not fs
            if args.audit:
                print('empty')
            continue
        h, = fs
        chk = irreducible_sample(h,PRIME)
        sign = sign_sample(h)
        # Together with the preceding full-degree irreducible sample, this
        # full-degree simple rational root certifies geometric irreducibility.
        std, = branches(i)
        for tr in C(range(5),3):
            M = triangle_projection(std[-1],P,tr,PRIME)
            if not det(M)%PRIME:
                singular.append((i,tr,det([r[:3] for r in M[:3]])%PRIME))
        if args.prime==PRIME and args.seed==0:
            sample = std
        else:
            sample, = branches(i,args.prime,args.seed)
        _,deg,sig,pts = sample
        total[deg] += 1
        if args.audit:
            print(deg,chk,sign)
        elif not args.polynomials:
            print(i,deg,*sig,*(a for pt in pts for a in pt))
    assert total=={2:1,3:4,4:4,5:5,6:5}
    assert singular==[(28,(0,1,4),147915)]
    if args.audit:
        print('all 19 passed',sorted(total.items()))
        print('189 full 4 by 4 minors, remaining (template, triangle, 3 by 3 minor)',singular)


if __name__=='__main__':
    main()
