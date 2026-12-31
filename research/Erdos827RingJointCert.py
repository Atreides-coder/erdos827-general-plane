"""Test all four coordinate projections of the simultaneous ring extension equations."""
from Erdos827RingJoint import *
from flint import nmod_poly
from collections import Counter
p=1000003
Omega=(U-a-b)*(a*b*V-(a+b)*r*g)-a*b*r*g
forbid=(a-b,1+r,1+g,r+g,Omega,a-1,a-r,a-g,b-1,b-r,b-g)
def clean(H,trace=False):
    tim=perf_counter()
    for t0 in forbid:
        while True:
            h,z=divmod(H,t0)
            if z:break
            H=h
    if trace:print('stripped',len(H),H.degrees(),round(perf_counter()-tim,3),flush=True)
    return H
def spec(H,k,values=(2,3,5,7)):
    b=H.subs({j:v0 for j,v0 in enumerate(values)if j!=k})
    bag=[0]*(H.degrees()[k]+1)
    for m,n in b.terms():bag[m[k]]=int(n)%p
    return nmod_poly(bag,p)
def calc(i,w=0,trace=False):
    tm=perf_counter()
    e=records(WINDOWS[w])[i]
    H=clean(build(form0(*e),trace),trace)
    S=[spec(H,k)for k in range(4)]
    assert not any(H.degrees()[4:]) and H and all(S)
    print('norm',w,i,names(e),len(H),H.degrees()[:4],tuple(z.degree()for z in S),round(perf_counter()-tm,3),flush=True)
    return S
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):calc(i,0,True)

