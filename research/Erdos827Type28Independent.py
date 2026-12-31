"""Exact first differentials after fixing triangle 014 in pattern 28."""
from itertools import combinations
from pathlib import Path
P=1000003
row, = (list(map(int,line.split())) for line in Path(__file__).with_name('Erdos827FourParam.txt').read_text().splitlines() if line.startswith('28 '))
A=list(zip(row[6::2],row[7::2]))
assert len(A)==5
def determinant(m):
    if not m: return 1
    return sum((-1)**i * x * determinant([r[:i]+r[i+1:] for r in m[1:]]) for i,x in enumerate(m[0]))%P
def direction(a,b,l,j):
    return (int(l==a)-int(l==b))*(-1)**j*pow(A[a][j]-A[b][j],-1,P)%P
labels=[(l,j) for l in (2,3) for j in (0,1)]
directions=[]
for i,(c,d) in enumerate([(1,2),(0,3),(1,4),(0,4)]):
    a,b = sorted(set(range(5))-{i,c,d})
    directions.append([(direction(a,c,l,j)+direction(a,d,l,j)-direction(b,c,l,j)-direction(b,d,l,j)) % P for l,j in labels])
assert determinant(directions)==0
V=[(-1)**i*determinant([r[:i]+r[i+1:] for r in directions[:3]])%P for i in range(4)]
assert V[3]==P-147915
print('tangent',V)
def diff(i,j):
    return [(A[i][k]-A[j][k])%P for k in range(2)]
v=[[0,0],[0,0],V[:2],V[2:]]
def wedge(a,b):
    return (a[0]*b[1]-a[1]*b[0])%P
def dv(i,j):
    return [(v[i][k]-v[j][k])%P for k in range(2)]
def dlog(i,j):
    return sum(c*pow(t,-1,P) for c,t in zip(dv(i,j),diff(i,j)))%P
for i,j,k in combinations(range(4),3):
    u,w=diff(i,k),diff(j,k)
    area=wedge(u,w)
    da=wedge(dv(i,k),w)+wedge(u,dv(j,k))
    dr=(dlog(i,j)+dlog(i,k)+dlog(j,k)-2*da*pow(area,-1,P))%P
    print(i,j,k,'log dR^2',dr)
    assert dr
def norm(i,j):
    z,w=diff(i,j)
    return z*w%P
lengths = [norm(i,j) for i,j in combinations(range(4),2)]
print('lengths squared', lengths)
assert len(set(lengths))==6
print('sum velocity', [(V[j]+V[j+2])%P for j in (0,1)])
assert (V[0]+V[2])%P
