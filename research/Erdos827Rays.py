"""Uniform exclusion of old slope coincidences at a moving hyperbola pole."""
from Erdos827MovingDirections import *
def jobs(n):
    for i,(g,a)in enumerate(pool(n)[1]):
        for j,(h,r)in enumerate(hs(n,g)):
            yield (n,i,j),a,g,h,r
def screen(n):
    won=Counter()
    E=marks(PP[n])
    for key,a,g,h,mult in jobs(n):
        pts,why=samples0(n,g,h,0,42)
        if not pts:
            print(key,a,'NONE',int(h.degrees()[2]),len(h),len(g),why,flush=True)
            continue
        for sig,A in pts:
            ne=len(set(m.RR(*t)for t in C(A,3)))
            z=any((m.sq(A[j],A[(j+1)%3])-m.sq(A[j],A[(j+2)%3]))%p==0 for j in range(3))
            won[ne,z]+=1
            if ne<7 or z:print(key,a,'OLD',ne,z,flush=True)
    print(n,won,flush=True)
if __name__=='__main__':
    for n in (list(map(int,sys.argv[1:]))or range(len(PP))): screen(n)
