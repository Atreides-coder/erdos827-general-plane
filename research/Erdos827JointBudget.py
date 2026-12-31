"""Exact small integer check for the orthocentric term in Erdos827JointBudget.md."""
from itertools import product, combinations

pairs = list(combinations(range(4), 2))
worst = [-10**5] * 10
for nv in product(range(3), repeat=6):
    n = sum(nv)
    if n > 9:
        continue
    cap = (9-n)//2
    gamma = (0,0,4,8,8)[cap]
    s = -3*(10-gamma)
    for x in range(4):
        p,r = (sum(x not in edge and k==i for edge,k in zip(pairs,nv)) for i in (1,2))
        d = 1+p+2*r
        h = n-p-2*r
        w = p+2*r-(d-2)**2
        cost = 1-w
        delta = max((2*u+h)*(d-2)-2*u for u in range(cap+1))
        s += delta-2*p-2*r-3*cost
    worst[n] = max(worst[n],s)
assert worst == [-30,-24,-14,-12,-18,-20,-38,-48,-70,-96]
print("orthocentric residual upper bounds by n:",worst)

# Five-person supports only. Four singleton positions all on a five-person
# hyperbola would force a good face, so u_T^5=0 on orthocentric faces.
loss = [10**5] * 10
for nv in product(range(3), repeat=6):
    n = sum(nv)
    if n > 9:
        continue
    s = 30
    for x in range(4):
        p,r = (sum(x not in edge and k==i for edge,k in zip(pairs,nv)) for i in (1,2))
        d = 1+p+2*r
        h5 = sum(x in edge and k==1 for edge,k in zip(pairs,nv))
        s -= h5*max(d-2,0)-p-3*(1-p-2*r+(d-2)**2)
    loss[n] = min(loss[n],s)
assert loss == [54,44,34,30,30,38,42,62,86,122]
assert all(value >= 10*((9-n)//2) for n,value in enumerate(loss))
print("five-person charge reserves by n:",loss)
