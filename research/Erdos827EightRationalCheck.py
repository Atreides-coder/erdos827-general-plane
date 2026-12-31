"""Integer certificate for successive rational recovery from eight anchors.
Python 3.10+ with assertions. See the accompanying note for the geometry
and for the upstream, independently required lower bound p >= 81.
"""
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

# A row is (denominator, sparse nonnegative integer weights).
# Columns 0..3 = triangles by number of removable labels
#         4..8 = chosen four-point marks by number of removable labels
#        9..11 = U->U, R->U, union of these
#           12 = sum of the next quantity after removing one R label.
ROWS = {
    10: [
        (2,{9:1}),
        (1,{11:1}),
        (2,{1:1,10:1,11:1}),
        (6,{1:1,3:1,7:6,10:8,12:2}),
        (4,{2:1,3:6,7:1,10:4,12:1}),
        (6,{2:1,3:10,4:1,8:1,10:6,12:1}),
        (12,{3:16,8:1,10:9,12:2}),
        (4,{3:2,12:1}),
        (4,{12:1}),
        (4,{12:1}),
        (5,{12:1}),
    ],
    11: [
        (1,{9:1}),
        (1,{11:1}),
        (1,{6:1,11:1}),
        (2,{1:1,7:2,11:2}),
        (2,{1:1,2:1,3:3,7:1,10:1,11:1}),
        (2,{1:1,2:2,3:4,10:1,11:1}),
        (2,{1:1,2:1,3:4,10:2,11:1}),
        (4,{1:2,2:2,3:8,4:2,10:4,11:1}),
        (15,{3:10,10:3,12:3}),
        (9,{3:1,12:2}),
        (5,{12:1}),
        (6,{12:1}),
    ],
    12: [
        (3,{9:1}),
        (3,{9:1}),
        (2,{9:1}),
        (2,{11:1}),
        (2,{11:1}),
        (2,{8:1,11:1}),
        (2,{8:1,11:1}),
        (2,{3:1,11:1}),
        (2,{3:1,10:1}),
        (3,{3:1,10:1}),
        (3,{3:1,10:1}),
        (38,{12:1}),
        (42,{12:1}),
    ],
}

# Coefficients of (number of P blocks, number of K blocks).
SCORE = {9:(7,2), 10:(6,1), 11:(6,1), 12:(1,0)}
LIMIT = {9:36,10:81,11:171,12:49}

def directed(marks):
    # Each ab;cd yields a,b -> c,d. For P supply the four records to a,
    # and the extra records d -> b and e -> c.
    out = [(i,j) for m in marks for i in m[:2] for j in m[2:]]
    if len(marks)==2:
        out += [(i,0) for i in range(1,5)]+[(3,1),(4,2)]
    assert len(set(out)) == len(out) == 2*SCORE[9][2-len(marks)]
    return out

def columns(n,r):
    for i in (0,1):
        triangles=[(0,1,2),(0,1,3),(0,2,4)][:3-i]
        marks=[(0,1,2,3),(0,2,1,4)][:2-i]
        records=directed(marks)
        for bits in product((0,1),repeat=5-i):
            t=sum(bits)
            if t>r or len(bits)-t>n-r:
                continue
            tri=[sum(bits[x] for x in f) for f in triangles]
            hits=[sum(bits[x] for x in f) for f in marks]
            rec=[bits[x] for x,y in records if not bits[y]]
            score=SCORE[n-1]
            after=(r-t)*score[i]
            for x,alive in enumerate(bits):
                if alive:
                    # Remove x and count the original marked edges that survive.
                    left=sum(x not in m for m in marks)
                    assert left in (0,1)
                    after+=left*score[1]
            col=[tri.count(k) for k in range(4)]
            col+=[hits.count(k) for k in range(5)]
            col+=[rec.count(0),rec.count(1),len(rec),after]
            yield col,SCORE[n][i]

def check_layer(n):
    rows=ROWS[n]
    assert len(rows)==n+1
    bounds=[]
    checked=0
    for r,(den,w) in enumerate(rows):
        u=n-r
        slots=[comb(r,k)*comb(u,3-k) for k in range(4)]
        slots+=[comb(r,k)*comb(u,4-k) for k in range(5)]
        slots+=[u*(u-1),r*u,u*(n-1),r*LIMIT[n-1]]
        assert den>0 and all(v>=0 for v in w.values())
        def dot(col):
            return sum(col[j]*v for j,v in w.items())
        for col,score in columns(n,r):
            assert dot(col)>=den*score
            checked+=1
        bounds.append(dot(slots)//den)
    assert max(bounds)<=LIMIT[n]
    print(f"n={n}, columns checked={checked}, bounds by r={bounds}")

def five_anchors():
    # A bad set U of size four would not have enough ways to cover the
    # 153 windows containing at least three of its points.
    weights=[4,4,6,10]
    cases=0
    for i in (0,1):
        triangles=[(0,1,2),(0,1,3),(0,2,4)][:3-i]
        marks=[(0,1,2,3),(0,2,1,4)][:2-i]
        for h in product((0,1),repeat=5-i):
            if sum(h)>4:
                continue
            cases+=1
            rec=[h[x] for x,y in directed(marks)[:4*len(marks)] if h[y]]
            hits=sum([0,0,2,9,9][sum(h[x] for x in f)] for f in marks)
            budget=sum(weights[sum(h[x] for x in t)] for t in triangles)
            budget+=17*rec.count(1)+2*rec.count(0)-12*(1-i)
            assert 4*(hits+i)<=budget
    cap=sum(w*comb(4,j)*comb(9,3-j) for j,w in enumerate(weights))
    cap+=17*12+2*36-12*81
    target=comb(4,3)*comb(9,2)+comb(4,4)*9
    assert cap==4*145<4*target
    print("five anchors: colored blocks",cases,"window bound",cap//4,"<",target)

def six_anchors():
    # x participates as the center of a P in 'a' cases and as a marked
    # observer in 'f' cases. The count 'z' includes every incident mark.
    amax=[(12-2*f)*((11-2*f)//3)//4 for f in range(7)]
    assert amax==[9,7,4,1,1,0,0]
    assert max(a+f for f,a in enumerate(amax))==9
    largest=-1
    for p in range(81,96):
        for k in range((286-3*p)//2+1):
            s=286-3*p-2*k
            for f,M in enumerate(amax):
                for a in range(M+1):
                    # K marks involving x as a base endpoint use two
                    # distinct x-triangles each, disjoint from center P.
                    z=2*a+2*f+min(k,(66-3*a)//2)
                    largest=max(largest,2*p+k+8*z+5*s//2)
    assert largest<comb(12,4)
    print("six anchors: max incident window bound",largest,"<",comb(12,4))

if __name__=='__main__':
    five_anchors()
    six_anchors()
    assert 2*LIMIT[9]==9*8
    for n in (10,11,12):
        check_layer(n)
    assert 66-(286-3*81)>12
    assert 8*81>13*LIMIT[12]
    print("OK: 36 integer rows checked, at least 50 retained P versus at most 49.")
