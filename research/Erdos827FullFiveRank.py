from flint import fmpz_mpoly_ctx
from itertools import combinations as C
from collections import Counter
R=fmpz_mpoly_ctx.get(('a','b','c'))
a,b,c=R.gens()
T=[a,-a,b,-b,c]
A=[(t*(a*b*c),a*b*c//t) for t in T]
allset=set(range(5))
def m(P,r):
    a,b,c,d=[P[i] for i in r]
    def mul(c,d):
        x,y=c;u,v=d
        return x*u-y*v,x*v+y*u
    def sub(x,y):return x[0]-y[0],x[1]-y[1]
    def e(c):return mul(sub(c,a),sub(c,b))
    u,v=e(c);x,y=e(d)
    return u*y-x*v
def tags(a,b,c):
    l=sorted([a,b,c,5])
    return [tuple([x,y]+[j for j in l if j not in (x,y)]) for x,y in C(l,2)]
freq=Counter()
for i in range(5):
    for j,k in C(sorted(allset-{i}),2):
        if j<4 and k==j^1:continue
        d,e=sorted(allset-{i,j,k})
        P=A+[tuple(A[j][r]+A[k][r]-A[i][r] for r in (0,1))]
        polys=[]
        for h in (i,j,k):
            l=tags(d,e,h)
            v=R.constant(1)
            for r in l:v*=m(P,r)
            polys.append(v)
        G=polys[0].gcd(polys[1]).gcd(polys[2])
        exc=R.constant(1)
        for t in T:exc*=t
        for x,y in C(T,2):exc*=x-y
        for q in C(T,4):
             z,u,v,w=q
             exc*=z*u*v*w-1
        rem=[h for h,_ in G.factor()[1] if exc%h!=0]
        assert rem==[] or rem==[a*a*b*b+1]
        if rem:freq["positive"]+=1
        else:freq['ok']+=1
assert freq==Counter(ok=12, positive=12)
print("Rank calculation",freq)
