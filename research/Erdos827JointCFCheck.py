"""Independent, standard-library audit of label coverage and recorded samples.
Does not certify the polynomial factorizations or the geometric prerequisites.
"""
from ast import literal_eval
from itertools import combinations, product
from pathlib import Path
import re

assert __debug__
base = Path(__file__).resolve().parent
P = 1000003
assert P % 4 == 3 and all(P%i for i in range(2,1001))


def orbit(t1,t2):
    result=set()
    for i,j,k,l in product(range(2),repeat=4):
        pair = "efcd" if l else "cdef"
        tr = str.maketrans("xLcdef", ("Lx" if i else "xL") +
                           pair[:2][::1-2*j] + pair[2:][::1-2*k])
        result.add(frozenset(frozenset(t.translate(tr)) for t in [t1,t2]))
    return result


def pairs(labels):
    ts = [frozenset(t) for t in combinations(labels,3)]
    return {frozenset(pair) for pair in combinations(ts,2)}


def table():
    six = pairs("xLcdef")
    passive = set(map(frozenset,["xcd","xef","Lcd","Lef"]))
    active = set(map(frozenset,["xLc","xLd","xLe","xLf"]))
    wm = pairs("Mcdef")
    cases = [("Mcd","Mef"),("Mce","Mcf"),("Mcd","cde"),("Mcd","Mce"),
             ("Mce","cde"),("Mcd","cef"),("Mce","Mdf"),("Mce","cdf")]
    parts = [pairs("cdef")] + [orbit(*case) for case in cases]
    assert set.union(*parts)==wm and sum(map(len,parts))==len(wm)==45
    assert len(parts[-1])==8
    known = set.union(*(orbit(*case) for case in [
        ("xce","xdf"), ("xce","Lce"), ("xce","xLc"), ("xLc","cdf"),
        ("xLc","def"), ("xce","cdf"), ("xce","Lcf"), ("xce","Ldf")]))
    # xLc=xLd and xLe=xLf. Change only the active triangle.
    partner = dict(zip("cdef","dcfe"))
    for cmp in list(known):
        for tri in cmp & active:
            a, = tri-set("xL")
            known.add((cmp-{tri}) | {frozenset("xL"+partner[a])})
    for pair in six:
        if pair & passive or pair <= active or pair in known: continue
        labels = set.union(*(set(t) for t in pair))
        assert len(labels)==4 and not {"x","L"}<=labels
    extra = set.union(*(orbit(*case) for case in [
        ("xLM","cdf"),("xLM","xce"),("xMc","cdf"),("xMc","def")]))
    closure = orbit("xce","xMc") | orbit("Lce","xMc")
    for edge in parts[-1]:
        c1,c2=sorted(edge,key=lambda t:"M" not in t)
        corner=c1 | set("xLM")
        left=set()
        for pair in pairs(corner):
            if all(len(t & set("cdef"))<=1 for t in pair):continue
            sub=frozenset(c2 if t==c1 else t for t in pair)
            assert len(sub)==2
            if sub in extra or sub in six:continue
            left.add(sub)
        assert len(left)==8 and left<=closure
    print("six anchors",len(six),"pairs; W_M",list(map(len,parts)),
          "CF cases",len(parts[-1]),"each corner reduces to eight comparisons")


def inv(x):
    return pow(x,-1,P)


def roots(a,b,c):
    delta=(b*b-4*a*c)%P
    t=pow(delta,(P+1)//4,P)
    assert (t*t-delta)%P==0
    return [(-b+i*t)*inv(2*a)%P for i in [1,-1]]


def side(k,j,p):
    # Intersect the two circles by expressing w as an affine function of z.
    h=j-k
    m=-(1+h*inv(p))*inv(1+h*p)%P
    b=(1+j*(p+inv(p)))*inv(1+h*p)%P
    a,b1=k*p,k*inv(p)
    points=[(z,(m*z+b)%P) for z in roots(m,b-m*a-b1,-a*b)]
    for z,w in points:
        for i,r in [(0,k),(1,j)]:
            assert ((z-i-r*p)*(w-i-r*inv(p))-r*r)%P==0
    # Determine the curve from its two antipodes and x=0.
    (z,w),(Z,W)=points
    assert (z,w)!=(Z,W)
    assert ((1-z-Z)*w*W-(1-w-W)*z*Z)%P==0
    return points, ((1-z-Z)*w*W%P,w*W%P,-z*Z%P)


def radius(a,b,c):
    # Solve the two linear bisectors for the actual circumcenter.
    u,v=(b[0]-a[0])%P,(b[1]-a[1])%P
    w,t=(c[0]-a[0])%P,(c[1]-a[1])%P
    det=inv(v*w-t*u)
    Z=(u*v*w-w*t*u)*det%P
    W=(v*w*t-t*u*v)*det%P
    assert (Z*v+W*u-u*v)%P==(Z*t+W*w-w*t)%P==0
    return Z*W%P


def verify(eps,key,params,transcript):
    k,j,p,q=params
    cd,(A,B,C)=side(k,j,p)
    ef,(a,b,c)=side(k,j*eps,q)
    m=(C*a-c*A)*inv(B*c-b*C)%P
    n=(b*A-B*a)*inv(B*c-b*C)%P
    S=(1+m-n)%P
    ms=[(u,(S-u)%P) for u in roots(1,-1-2*m,m*S)]
    if key=="right":
        assert S==0
        ms=[x for x in ms if x!=(0,0)]
        assert len(ms)==1
    rows=[]
    for u,v in ms:
        assert (u*u-u-(u-v)*m)%P==(v*v-v-(u-v)*n)%P==0 and u!=v
        points=[(0,0),(1,1),(u,v)]+cd+ef
        vals={idx:radius(*(points[i] for i in idx)) for idx in combinations(range(7),3)}
        assert min(vals.values())>0
        for r in (0,1,2):
            for w in [(3,4),(5,6)]:
                nb=[z for z in range(3) if z!=r]
                assert vals[(*nb,w[0])]==vals[(*nb,w[1])]
        windows=[[2,3,4,5,6]]+[[0,1,2,h,l] for h,l in product((3,4),(5,6))]
        rows.append([len({vals[t] for t in combinations(win,3)}) for win in windows])
        if key=="CC":
            assert (vals[0,2,3]==vals[0,2,5]) == (rows[-1][0]<10)
    # Each unordered endpoint pair may be returned in reverse order.
    assert any(sorted([[r[0]]+[r[1+(i^mask)] for i in range(4)] for r in rows]) ==
               sorted(transcript) for mask in range(4)), (key,params,rows,transcript)
    if key!="CC":
        assert all(row[0]==10 for row in rows)


def samples():
    total=0
    for src in ["Geometry","Closure"]:
        count=0
        for line in (base/("Erdos827JointCF"+src+".txt")).read_text().splitlines():
            if line.startswith("sign "):eps=int(line.split()[1])
            match=re.search(r"(\([\d, ]+\)) (\[\[.*?\]\])",line)
            if not match:continue
            if src=="Closure":eps=int(line.split()[0])
            verify(eps,line.split()[0],literal_eval(match[1]),literal_eval(match[2]))
            count+=1
        print(src,count,"recorded specializations reproduced")
        total+=count
    assert total==32


if __name__=="__main__":
    table()
    samples()

