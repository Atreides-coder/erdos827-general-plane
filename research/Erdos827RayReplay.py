"""A common angular spectrum on each rank-two exceptional pentad.
Run after verifying Erdos827MovingProof.py eb."""
from Erdos827RayUnits import *
seeds={(5,53,0):1,(5,120,1):1,(10,18,0):3,(10,70,0):3,(10,89,0):3,
       (13,15,0):4,(13,76,0):4,(13,90,0):4}
def replay(N=None,minus=False,sumcheck=False,dynamic=False):
    stats=Counter();mx=0
    for n in (N or range(len(PP))):
        ff=pool(n)[0]
        H=[show((tuple(sorted((edge(i,3),edge(j,3)))),tuple(sorted((edge(i,4),edge(j,4))))))
           for (i,j),(a,b)in zip(PP[n],base0(PP[n]))if (a,b)==(3,4)]
        assert ff==([] if minus else H)
        print('chart',n,rep(PP[n]),'forced',ff,'auxiliary conditions',len(pool(n)[1]),flush=True)
        for key,a,g,h,mult in jobs(n):
            stats['factors']+=1
            pts,why=samples0(n,g,h,{(5,17,1):1}.get(key,0) if sumcheck else {(5,46,1):1}.get(key,0) if minus else seeds.get(key,0),42)
            if not pts:
                if impossible(n,g,h):
                    t0='pencil'
                else:
                    J=getJ(n,g,h)
                    if deg(J):
                        pts,why=samples0(n,J,h)
                        assert pts,(key,why)
                        t0='clean'
                    else:t0='unit'
                print(key,a,t0,flush=True)
                stats[t0]+=1
                if not pts:continue
            E=marks(PP[n])
            if dynamic:
                checked=[verified(n,E,a,A)for sig,A in pts]
                if pts and any(sum(r[1].values())>7 for r in checked):
                    J0=g
                    for trial in range(1,25):
                        B,err=samples0(n,J0,h,trial)
                        if B and all(sum(verified(n,E,a,A)[1].values())<=7 for sig,A in B):
                            pts=B;checked=[verified(n,E,a,A)for sig,A in pts]
                            print('trial',key,trial,flush=True)
                            break
            for ix,(sig,A) in enumerate(pts):
                success,left=checked[ix]if dynamic else verified(n,E,a,A)
                stats['old roots']+=1
                stats['removed tracks']+=len(success)
                mx=max(mx,sum(left.values()))
                print(key,sig,success,left,flush=True)
                assert sum(left.values())<=7,(key,sig,success,left)
    print('end',sorted(stats.items()),'maximum residual capacity',mx)
if __name__=='__main__':replay(list(map(int,sys.argv[1:])))
