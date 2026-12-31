"""Exact polynomial certificates and small graph bounds. No sampling."""
from itertools import combinations, product
from math import comb
from flint import fmpz_mpoly_ctx

if not __debug__:
    raise SystemExit("assertions must be enabled")
A = fmpz_mpoly_ctx.get(("a","b","c","d","t"))
a,b,c,d,t = A.gens()


def circle(u,v,w):
    p = u*v*w
    return [p, (u+v+w)*p+1, u*v+v*w+u*w+p*p, (u*v+v*w+u*w)*p+u+v+w]


def det(m):
    if len(m)==1:
        return m[0][0]
    return sum((-1)**i * r[0] * det([q[1:] for q in m[:i]+m[i+1:]])
               for i,r in enumerate(m))


def check_four_cycle():
    rows = [circle(a,b,t),circle(b,c,-t),circle(c,d,t)]
    for row,params in zip(rows,[(a,b,t),(b,c,-t),(c,d,t)]):
        for z in params:
            assert row[0]*(z**4+1)-row[1]*z**3-row[2]*z+row[3]*z**2 == 0
    W,L,N,Z = [(-1)**i * det([q[:i]+q[i+1:] for q in rows]) for i in range(4)]
    assert all(sum(x*y for x,y in zip(row,[W,L,N,Z])) == 0 for row in rows)
    H = L**2 + N**2 - W*Z
    pref = 2*t*(c-t)*(b-t)*(b-d)*(b-c)*(b*c*t**2+1)*(b*c*d*t-1)*(a-c)*(a*b*c*t-1)
    F = H // pref
    assert F*pref == H and len(F)==30 and F.degrees()[3]==2
    U = (a*c*t*t-1)*(b+d) - (b*d*t*t-1)*(a+c)
    V = (a*c*t*t-1)*(b*d*t*t-1)+t*t*(a+c)*(b+d)
    D = (1+a*a*t*t)*(1+b*b*t*t)*(1+c*c*t*t)
    # Also check elimination by direct homogenized substitution in d.
    for f,v in [(U,(b-c)*(a+c)*(a*b*t*t+1)), (V,t*(a*b*c*V.subs({"d":0})-V.derivative(3)))]:
        coeff = f.derivative(3)
        const = f.subs({"d":0})
        assert coeff*d + const == f
        F0 = F.subs({"d":0})
        F1 = F.derivative(3).subs({"d":0})
        F2 = (F - F0 - d*F1)//(d*d)
        assert F==F0+d*F1+d*d*F2 and not F2.derivative(3)
        assert coeff**2*F0 - coeff*const*F1 + const**2*F2 == -D*v
        assert F.resultant(f,3) == -D*v
    print("4-cycle: circle rows, minors, exact quotient, both resultants and direct elimination checked.")


def check_rectangle():
    p,k = a,b
    # h^2=1-p^2, q^2=1-k^2.
    h2,q2 = 1-p*p,1-k*k
    u=p+k
    assert (u*u+q2+h2)**2-4*q2*h2 == 4*u*u
    assert (p*p+q2)*q2 - u*u - h2 == (p+k)*((1-k*k)*p-k*(3-k*k))
    print("Rectangle: norm product and factored radius equation checked.")


def graph_bounds():
    for n in range(4,9):
        # shortest cycle length L >=6. External vertices use <=1 neighbour on the cycle.
        print("vertices",n,"edges <=",max([n-1]+[n+comb(n-L,2) for L in range(6,n+1)]))
    for n in (8,9):
        for i,j in product(range(5),range(3)):
            if 2*i+3*j > n-1 or i+j<2:
                continue
            q = i+2*j
            w = comb(q,2)-j
            assert 4*w<=6*q+j
            if n==8:
                assert w<=q+j
                print("8-point link",i,j,"edges",q,"windows",w,"loss",q+j-w)
    # Last two links, x uses 03 and y uses 12. Other edges in either
    # link outside ab come from the same list of triangles xyj.
    def link_ok(diagonal, neighbours):
        edges=[diagonal]+[(4,i) for i in neighbours]  # 4 = other observer
        if not any(set(e).isdisjoint(f) for e,f in combinations(edges,2)):
            return False
        degrees=[sum(i in e for e in edges) for i in range(5)]
        return max(degrees)<=2 and all(min(degrees[i],degrees[j])<=1 for i,j in edges)
    for mask in range(16):
        N=[i for i in range(4) if mask>>i&1]
        assert not (link_ok((0,3),N) and link_ok((1,2),N))
    print("Last two links: all 16 common neighbourhoods rejected.")


def check_incidence_cost():
    # Label the distinguished disjoint paths first, the isolated edge last.
    # Grow every possible subcubic completion; only paths of length <=4
    # between the new endpoints can create a prohibited cycle.
    for m,k0 in [(0,1),(0,2),(1,1)]:
        n = 7-2*m
        adj = [set() for _ in range(n)]
        for i in range(k0):
            for j in (3*i,3*i+2):
                adj[3*i+1].add(j)
                adj[j].add(3*i+1)
        pool = [(i,j) for i,j in combinations(range(n),2) if j not in adj[i]]
        scores = []
        def grow(start,g,eta):
            scores.append(2*(7-2*m-g)+eta)
            for t0 in range(start,len(pool)):
                i,j = pool[t0]
                if len(adj[i])==3 or len(adj[j])==3:
                    continue
                seen = {i}
                for _ in range(4):
                    seen |= {v for u in seen for v in adj[u]}
                if j in seen:
                    continue
                adj[i].add(j)
                adj[j].add(i)
                grow(t0+1,g+1,eta+(i<3*k0)+(j<3*k0))
                adj[i].remove(j)
                adj[j].remove(i)
        grow(0,m+2*k0,0)
        assert min(scores)>=(2-m)*k0
        print("Observation",m,"paired paths",k0,"completions",len(scores),"minimum 2s",min(scores))


if __name__=="__main__":
    check_four_cycle()
    check_rectangle()
    graph_bounds()
    check_incidence_cost()
