"""Check the finite compatibility consequence needed for seven supported points.

Inputs are the 499 candidate rows, with the two endpoint references read from
the actual Lean table. This is an independent integer-interval check. Passing
it does not prove the completeness of that table.
"""
from argparse import ArgumentParser
from ast import literal_eval
from functools import cache
from itertools import combinations
from pathlib import Path
from collections import Counter
import json
import re
from flint import arb, ctx, fmpz_poly

HERE = Path(__file__).resolve().parent
ANCHORS = [(3,12),(6,6),(12,3),(18,2),(-18,-2)]
SCALE = 1 << 64
RADIUS_SCALE = 1 << 52


def plus(a,b):
    return a[0]+b[0], a[1]+b[1]


def minus(a,b):
    return a[0]-b[1], a[1]-b[0]


def times(a,b):
    products = (a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(products),max(products)


def square(a):
    low,high = a
    return (0 if low <= 0 <= high else min(low*low,high*high),max(low*low,high*high))


def table():
    root = (HERE/"RootPairCover.lean").read_text().split("def pairRefs :",1)[1].split("]",1)[0]
    rows = [((int(a),int(b),int(c)),(int(d),int(e),int(f))) for a,b,c,d,e,f in re.findall(
        r"\(⟨(\d+),(\d+),(\d+)⟩,⟨(\d+),(\d+),(\d+)⟩\)",root)]
    if len(rows) != 499:
        raise ValueError("Unexpected pair table representation")
    vertices = sorted({v for row in rows for v in row})
    index = {v:i+len(ANCHORS) for i,v in enumerate(vertices)}
    return vertices, [(index[a],index[b]) for a,b in rows]


def coordinates(vertices, proposals=None):
    ctx.prec = 320
    source = (HERE/"SupportData.lean").read_text().split("def supportEquation",1)[1]
    models = []
    radicands = []
    for rad,expr in re.findall(r"^  \((\d+),(\[.*?\])\)",source,re.M)[:18]:
        radicands.append(int(rad))
        radical = arb(int(rad)).sqrt()
        terms = {tuple(ij):c for ij,c in literal_eval(expr)}
        models.append([terms.get((u,v,0),0)+radical*terms.get((u,v,1),0)
                       for u,v in ((2,0),(1,1),(0,2),(1,0),(0,1))])
    polys = json.loads((HERE/"certified_root_cover_inputs.json").read_text())

    @cache
    def root(poly,band):
        row = polys[poly]
        l,h = sorted((l,h) for _,l,h in row["root_bands_by_original_index"])[band]
        d = row["denominator"]
        choices = [z.real for z,_ in fmpz_poly(row["coefficients"]).complex_roots()
                   if z.imag.is_zero() and l < z.real*d and z.real*d < h]
        assert len(choices)==1
        return choices[0]

    def walls(z):
        lower = int((z*SCALE).mid().floor().unique_fmpz())-1
        upper = lower+3
        assert lower < z*SCALE and z*SCALE < upper
        return lower,upper

    coords = [((x*SCALE,x*SCALE),(y*SCALE,y*SCALE)) for x,y in ANCHORS]
    for i,poly,k in vertices:
        t = root(poly,k)
        if proposals is not None:
            from math import isqrt
            fine = 1 << 144
            low = int((t*fine).mid().floor().unique_fmpz())-1
            assert low < t*fine and t*fine < low+3
            proposals.append((low,isqrt(radicands[i]*fine*fine)))
        if i==17:
            coords.append((walls(t),walls(t)))
            continue
        a,b,c,lx,ly = models[i]
        oi,bi = (0,1) if i<5 else ((0,2) if i<10 or i in (15,16) else (1,2))
        x,y = ANCHORS[oi]
        dx,dy = ANCHORS[bi][0]-x,ANCHORS[bi][1]-y
        u,v = -dy+dx*t,dx+dy*t
        q = a*u*u+b*u*v+c*v*v
        lin = (2*a*x+b*y+lx)*u+(b*x+2*c*y+ly)*v
        assert not q.contains(0)
        coords.append((walls(x-u*lin/q),walls(y-v*lin/q)))
    return coords


class RadiusCheck:
    def __init__(self,coords):
        self.coords = coords
        self.triples = list(combinations(range(5),3))
        self.singles = [{(a,b):self.radius(a,b,i) for a,b in combinations(range(5),2)}
                        for i in range(len(coords))]
        self.fixed = {k:self.radius(*k) for k in self.triples}

    def distance(self,i,j):
        x,y = self.coords[i]
        u,v = self.coords[j]
        return plus(square(minus(x,u)),square(minus(y,v)))

    def radius(self,i,j,k):
        (x,y),(u,v),(a,b) = [self.coords[t] for t in (i,j,k)]
        area = minus(times(minus(x,a),minus(v,b)),times(minus(y,b),minus(u,a)))
        d = square(area)
        if d[0] == 0:
            return None
        ij,jk,ik = self.distance(i,j),self.distance(j,k),self.distance(i,k)
        # Squared distances and the unnormalized area each carry SCALE^2.
        # The ratio has scale SCALE^2, which is divided out explicitly.
        div = SCALE*SCALE
        lower = (ij[0]*jk[0]*ik[0]*RADIUS_SCALE)//(d[1]*div)
        den = d[0]*div
        upper = (ij[1]*jk[1]*ik[1]*RADIUS_SCALE+den-1)//den
        return lower,upper

    @staticmethod
    def separated(radii):
        if None in radii:
            return False
        ordered=sorted(radii)
        return all(a[1]<b[0] for a,b in zip(ordered,ordered[1:]))

    def witness(self,i,j):
        mixed={}
        for w,abc in enumerate(self.triples):
            for a in abc:
                if a not in mixed:
                    mixed[a] = self.radius(a,i,j)
            radii=[self.fixed[abc],*(mixed[a] for a in abc)]
            for a,b in combinations(abc,2):
                radii.extend((self.singles[i][a,b],self.singles[j][a,b]))
            if self.separated(radii):
                return w
        return None

    def triple_witness(self,i,j,k):
        for a,b in combinations(range(5),2):
            if self.separated([self.radius(*t) for t in combinations((a,b,i,j,k),3)]):
                return (a,b)
        return None


def main(output=None):
    vertices,rows = table()
    coords = coordinates(vertices)
    print("Vertices and ordered pair rows:",len(vertices),len(rows),flush=True)
    check = RadiusCheck(coords)
    adjacent=[set() for _ in coords]
    counts=Counter()
    first = len(ANCHORS)
    for i,j in combinations(range(first,len(coords)),2):
        w=check.witness(i,j)
        counts[w]+=1
        if w is None:
            adjacent[i].add(j)
            adjacent[j].add(i)
    misses=[r for r in rows if r[1] not in adjacent[r[0]]]
    residual=[]
    triples=Counter()
    for row,(a,b) in enumerate(rows):
        for c in sorted(adjacent[a]&adjacent[b]):
            w=check.triple_witness(a,b,c)
            triples[w]+=1
            if w is None:
                residual.append((row,c-first))
    print("Pair tests by first separating window:",counts,flush=True)
    print("Saved rows directly excluded:",len(misses),flush=True)
    print("Common neighbors by first separating window:",triples,flush=True)
    alias = (vertices.index((10,1,0)),vertices.index((16,2,0)))
    # Their chart parameters are -3 and -9 and both give (15,-3);
    # EndpointCoincidence.lean verifies this exact equality.
    triples_left = {tuple(sorted((*[v-first for v in rows[r]],c))) for r,c in residual}
    unrelated = [triple for triple in triples_left if not set(alias)<=set(triple)]
    print("Cases involving the identified chart point:",len(residual),len(triples_left),"distinct triples",flush=True)
    print("Cases still requiring a geometric check:",len(unrelated),flush=True)
    if unrelated:
        raise ValueError(unrelated[:30])
    if output:
        output.write_text(json.dumps({"coordinate_scale":SCALE,"radius_scale":RADIUS_SCALE,"vertices":vertices,
            "coordinates":coords[first:],"rows":[(i-first,j-first) for i,j in rows],
            "surviving_edges":[(i-first,j-first) for i in range(first,len(coords)) for j in sorted(adjacent[i]) if i<j],
            "residual":residual},separators=(",",":"))+"\n")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    main(parser.parse_args().output)
