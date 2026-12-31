"""Small integer audit for Erdos827StarSum.md.  No solver needed."""
from itertools import combinations, combinations_with_replacement
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

# For one small component: size, number of marks, number of paid holes.
atoms = [(1,0,0),(2,1,0),(2,0,1),(3,2,0),(3,1,1),(3,1,2),(3,0,2),(3,0,3)]
def caps(m):
    d,r = divmod(m,3)
    return (8*d+4*(r==2),4*d+2*(r==2),2*m-(-m)%3)
for m in range(1,287):
    for u,j,z in atoms:
        if m >= u:
            v = int(j==1 and z==2)
            for a,b,c in zip(caps(m-u),(4*j+z,2*j+z,3*j+2*z-v),caps(m)):
                assert a+b<=c

limits = {4:6,5:10,6:15,7:9}
rows = []
for h in range(1,11):
    for K in combinations_with_replacement(range(4,8),h):
        n = sum(K)
        if n > 43:
            continue
        m = 286-n
        x,y,z = caps(m)
        # l is the number of unpeeled pentads.
        lower = max(734-x,375-y,(570-z)//2)
        U = sum(k//2 for k in K)
        edgecap = sum(limits[k] for k in K)
        doubles = sum(i//2 for i,j in combinations(K,2))
        # Every assigned edge is unique or paired with another component.
        effective = sum(min(limits[i],sum(min(i,j)//2 for j in K))
                        for i in K)
        upper = min(U+doubles, (U+effective)//2)
        for l in range(lower,upper+1):
            key = ''.join(map(str,K))
            print(key, 'l',l,'max B',l+y,'max B+C',2*l+z)
            rows.append((key,l))
            if h==3:
                # All unique slots and all component-pair capacities used.
                assert l==U+doubles
                assert K[0]==4 and (l==15 or K[1]==4)
            if h==4 and l==16:
                assert K==(4,4,4,4) and 2*l==U+edgecap
assert rows==[('444',12),('445',12),('446',13),('466',15),
             ('4444',15),('4444',16)]

# Verify the strict threshold for the old seven-point inequality (26).
bound = Fraction(1716*586795886035104,7*120*504*10**10)
slope = Fraction(16*441129095,10**10)
assert bound + slope * (194+Fraction(3,7)) > 375
assert 9*192-6 < 1729-5
assert 9*193-10 < 1729-1
assert 8*133-5 < 12*88+4
assert 8*133-10 < 12*88
assert 9*194-12 < 12*134+132
print('C=193 and C=194 deletion contradictions verified.')
print('All scalar checks passed. Incidence and matching arguments are in the note.')
