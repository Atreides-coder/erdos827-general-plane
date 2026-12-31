"""A chart for the three marked five-set, with one triangle of rank two fixed."""
from Erdos827FourParam import *
from Erdos827DropPair import Ps,make as make0,base as base0
from functools import cache
import sys
def orbit(P):
    return min(tuple(tuple(sorted(g[x]for x in P[g.index(i)]))for i in range(3))
               for g in [(0,i,3-i,h,7-h) for i in (1,2)for h in (3,4)])
PP=sorted(set(orbit(p) for p in Ps))
assert len(PP)==33
def basecurve(P,ij):
    L=sorted(V-set(ij))+list(ij)
    rev=lambda old: L.index(old)
    P=tuple(tuple(sorted(map(rev,P[L[i]]))) if L[i]<3 else None for i in range(5))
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
    assert F[3]==F[4]==0 and F[0] and not F[1]
    units.extend(d)
    units.extend(q(i,j) for q in (dx,dy) for i,j in C(range(5),2))
    for rem in (1,2):
        units.extend(mark(*sorted(V-{rem}-set(p)),*p) for p in C(sorted(V-{rem}),2))
    rows = [[D*D,X*D,Y*D,X*Y,X*X,Y*Y] for X,Y,D in zip(z,w,d)]
    units.extend(det([rows[i][:k] for i in lab]) for k in (3,4) for lab in C(range(5),k))
    units.append(det([r[:3]+r[4:] for r in rows]))
    assert all(units)
    units = {str(h):h for q in units for h,mul in q.factor()[1]}
    return strip(F[0],units),units,z,w,d
@cache
def abc(n):
    P=PP[n]
    # local to global order in Erdos827DropPair
    f,units,z,w,d=basecurve(P,(1,2))
    return f,units,z,w,d
def see():
    for j,P in enumerate(PP):
        f,units,z,w,d=abc(j)
        print(j,rep(P),[q.degrees()[2:] for q,m in f.factor()[1]],len(f),flush=True)
if __name__=='__main__':see()
