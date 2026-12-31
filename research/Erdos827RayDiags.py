"""Directions of segment midpoints relative to the possible hyperbola axes."""
from Erdos827RayMinus import *
from Erdos827PoleMasks import tracks
def denvec(n,items,sgns):
    co=coords(n)
    return tuple(sum(s0*co[i][k]*prod(co[j][2]for j in items if j!=i)for i,s0 in zip(items,sgns))for k in (0,1))
def cases(n):
    D=dirs(n)
    for (a,b),bs in tracks(n)[0]:
        k=bs[0]
        K=edge(k,a),edge(k,b)
        E,F=D[K[0]],D[K[1]]
        for i in sorted(V-{a,b}):
            j=i
            r,t0=denvec(n,(i,a,b),(2,-1,-1))
            for sg in (1,-1):
                yield (K,((i,j),(a,b),(5,5+sg))),r**2*E[1]*F[1]-sg*t0**2*E[0]*F[0]
@cache
def poolS(n):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}
    use={}
    forced=[]
    for r,y in cases(n):
        a=show(r)
        if not y or not y%f:forced.append(a);continue
        for g,l in y.factor()[1]:
            if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
            use.setdefault(str(g),(g,[]))[1].append(a)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
if __name__=='__main__':
    yr.pool=poolS;rp.pool=poolS
    if '--screen'in sys.argv:
        for n in range(len(PP)):
            print('forced',n,poolS(n)[0])
            yr.screen(n)
    else:rp.replay(list(map(int,sys.argv[1:])),minus=True,dynamic=True)
