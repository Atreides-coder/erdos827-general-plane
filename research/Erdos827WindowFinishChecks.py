from Erdos827WindowFinish import *
from Erdos827OneWindowChecks import trialsets
b=[(2,0),(-1,1),(-1,-1),(7,1),(-5,3)]
p,g,s=run(b,3)
passed=0
for i,A in enumerate(g):
 for j in sorted(A):
    result=verify(b,3,[p[i],p[j]])
    assert result['success'] and result['tested']==21
    passed+=1
print('all pair cliques',passed)
for k in cliques(g,3):
    print('triple',k,verify(b,3,[p[i]for i in k]))
for j,P in enumerate(trialsets()):
    r=verify(P,1,[])
    print(j+1,r)
    assert r['success'] and r['tested']==56
P=[(i,i*i) for i in range(1,14)]
r=verify(P,1,[])
print('13 point control',r['tested'],len(r['good']),r['marked'])
assert r['GP'] and r['tested']==1287 and not r['success']
assert 'cyclic' in verify([(0,0),(1,0),(1,1),(0,1)],1,[])
assert 'collinear' in verify([(0,0),(1,0),(0,1),(0,2)],1,[])
a,c,_=R3.gens()
z=polynomial_of_ratio(a*a-c*c+a-c,a-c,[X*X-2,X*X-2])
assert z(1)==0
print("GP controls and singular denominator test passed")
base=[list(trialsets())[3][i] for i in (0,1,2,5,6)]
points,adj,stats=run(base)
z=[i for i,p in enumerate(points) if p.field.mod.degree()==8]
assert len(z)==16 and not any(i in z or j in z for i,L in enumerate(adj) for j in L)
for i in z:
    p=points[i]
    f=polynomial_of_ratio(lifted(p.coords[0],0),R3.constant(Q(1)),[p.field.mod])
    assert f.degree()==8 and f.factor()[1][0][0].degree()==8
    r=verify(base,1,[p])
    assert r['success'] and r['tested']==6 and r['marked']==0
print('degree-8 single-point tests',len(z),'incident edges',0,stats)
toy=[set(range(i+1,8)) for i in range(8)]
assert supported_graph(toy,lambda _:True)==toy
assert not any(supported_graph(toy,lambda t:t!=(0,1,2)))
assert not any(supported_graph(adj,lambda _:True))
print('six common neighbors check passed')
