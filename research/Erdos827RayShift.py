"""Exclude support circle centers on old parallels, or certain translated perpendiculars."""
from Erdos827RayCenters import *
def extra(n,ch,i,k,l,sg):
    co=coords(n)
    a,b=ch
    za,wa,da=co[a];zb,wb,db=co[b]
    J,K,L=(wb*da-wa*db)*da*db,(zb*da-za*db)*da*db,za*wa*db**2-zb*wb*da**2
    zi,wi,di=co[i];zk,wk,dk=co[k];zl,wl,dl=co[l]
    x,y,d=zk*dl-zl*dk,wk*dl-wl*dk,dk*dl
    if sg==1:A,B,C0=y*di,-x*di,x*wi-y*zi
    else:A,B,C0=y*di*d,x*di*d,-d*(x*wi+y*zi)-di*x*y
    Z,W,D=B*L-K*C0,C0*J-L*A,A*K-J*B
    N,U=(Z*da-za*D)*(W*da-wa*D),(D*da)**2
    if not U:
        assert sg<0 and edge(k,l)==ch and i not in ch
        return None
    if not N:return N,O
    h=N.gcd(U)
    return N//h,U//h
@cache
def poolX(n):
    f,units,*_=abc(n)
    dones={str(g)for g,a in factors(n,'eb')}
    use={};forced=[];E=table(n)
    for e,q in tracks(n)[1]:
        c=min((t0 for t0 in E if E[t0]==q),key=lambda t0:(-len(set(e)&set(t0)),sum(i in(1,2)for i in t0)))
        M,N=rawrr(n,c)
        for i,k,l in permutations(range(5),3):
            for sg in ((1,-1) if i in e else (1,)):
                if sg>0 and k>l:continue
                D0,D1=extra(n,e,i,k,l,sg)
                if not D0:continue
                y=N*D0-M*D1
                name=''.join(map(str,e))+'-'+''.join(map(str,c))+'-x'+''.join(map(str,(i,k,l,sg)))
                if not y or not y%f:forced.append(name);continue
                for g,mul in y.factor()[1]:
                    if str(g)in units or str(g)in dones or not any(g.degrees()[2:]):continue
                    use.setdefault(str(g),(g,[]))[1].append(name)
    return forced,sorted(use.values(),key=lambda p0:str(p0[0]))
if __name__=='__main__':
    yr.pool=poolX;rp.pool=poolX
    if '--screen'in sys.argv:
        for n in (list(map(int,sys.argv[2:])) or range(len(PP))):
            print('forced',n,poolX(n)[0],len(poolX(n)[1]),flush=True)
            yr.screen(n)
    else:rp.replay(list(map(int,sys.argv[1:])),minus=True,dynamic=True)
