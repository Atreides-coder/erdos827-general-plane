"""Exclude alignment of the center of a support circle with an old line."""
from Erdos827RaySums import *
from Erdos827PoleMasks import table
from math import prod
def rawrr(n,t0):
    V0=coords(n)
    N=-prod(prod(dirs(n)[e])for e in C(t0,2))
    W=[V0[i] for i in t0]
    D=det([list(t)for t in W])**2 * prod(d for a,b,d in W)**2
    k=N.gcd(D)
    return N//k,D//k
def centerline(n,ch,f):
    co=coords(n)
    a,b=ch;i,j=f
    # z,w,d point arithmetic. Line ij has eq w_ji z - z_ji w + (z_j w_i - w_j z_i)=0
    def line(i,j):
        zi,wi,di=co[i];zj,wj,dj=co[j]
        return wj*di-wi*dj,zi*dj-zj*di,zj*wi-wj*zi
    def bis(a,b):
        za,wa,da=co[a];zb,wb,db=co[b]
        return (wb*da-wa*db)*da*db,(zb*da-za*db)*da*db,za*wa*db**2-zb*wb*da**2
    A,B,C0=line(i,j)
    J,K,L=bis(a,b)
    Z,W,D=B*L-K*C0,C0*J-L*A,A*K-J*B
    x,y,d=co[a]
    N,U=(Z*d-x*D)*(W*d-y*D),(D*d)**2
    assert U
    if not N:return N,O
    h=N.gcd(U)
    return N//h,U//h
@cache
def poolC(n):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}
    use={};forced=[];E=table(n)
    for e,q in tracks(n)[1]:
        c=min((t0 for t0 in E if E[t0]==q),key=lambda t0:(-len(set(e)&set(t0)),sum(i in(1,2)for i in t0)))
        M,N=rawrr(n,c)
        for x in edges:
            D0,D1=centerline(n,e,x)
            if not D0:continue
            y=N*D0-M*D1
            name=''.join(map(str,e))+'-'+''.join(map(str,c))+'-'+''.join(map(str,x))
            if not y or not y%f:forced.append(name);continue
            for g,l in y.factor()[1]:
                if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
                use.setdefault(str(g),(g,[]))[1].append(name)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
if __name__=='__main__':
    yr.pool=poolC;rp.pool=poolC
    if '--screen'in sys.argv:
        for n in (list(map(int,sys.argv[2:])) or range(len(PP))):
            print('forced',n,poolC(n)[0],len(poolC(n)[1]),flush=True)
            yr.screen(n)
    else:rp.replay(list(map(int,sys.argv[1:])),minus=True,dynamic=True)
