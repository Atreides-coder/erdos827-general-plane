"""Exact six-point obstruction for Erdos #827, k=5. Python 3.10+ and Singular.

A witness is recorded as (omitted vertices, chosen common side). No
uniqueness assumption. Diagonalise binomial equations on the direction
torus, then use the actual direction determinants in characteristic zero.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, lcm
from pathlib import Path
import argparse
import subprocess
import tempfile


def pair(i, j):
    return (i, j) if i < j else (j, i)


def possible(table, size):
    # Graph on triangles, with one comparison for each marked four-set.
    # Each component has at most two edges (orthocentric lemma).
    edges = []
    for omitted, base in table.items():
        opposite = set(range(size)) - set(omitted) - set(base)
        assert len(opposite) == 2 and len(omitted) == size - 4
        edge = {tuple(sorted((*base, x))) for x in opposite}
        edges.append(edge)
    return all(sum(bool(edge & other) for other in edges) <= 2 for edge in edges)


def diagonalize(rows):
    # Row changes preserve the equations. Column changes act on exponent
    # vectors, tracked by U. Divisibility of successive pivots is unnecessary.
    m = [row[:] for row in rows]
    n = len(m[0])
    U = [[int(i == j) for i in range(n)] for j in range(n)]
    pivots = []
    for k in range(min(n, len(m))):
        candidates = [(abs(x), i, j) for i, row in enumerate(m)
                      for j, x in enumerate(row) if i >= k and j >= k and x]
        if not candidates:
            break
        _, i, j = min(candidates)
        m[i], m[k] = m[k], m[i]
        for row in m + U:
            row[j], row[k] = row[k], row[j]
        while True:
            i = next((i for i in range(k+1, len(m)) if m[i][k]), None)
            if i is not None:
                q = m[i][k] // m[k][k]
                m[i] = [a-q*b for a, b in zip(m[i], m[k])]
                if m[i][k]:
                    m[k], m[i] = m[i], m[k]
                continue
            j = next((j for j in range(k+1, n) if m[k][j]), None)
            if j is None:
                break
            q = m[k][j] // m[k][k]
            for row in m + U:
                row[j] -= q*row[k]
            if m[k][j]:
                for row in m + U:
                    row[j], row[k] = row[k], row[j]
        pivots.append(abs(m[k][k]))
    assert all(x == 0 for i, row in enumerate(m) for j, x in enumerate(row) if i != j)
    return pivots, U


def branches(table, size, reverse=False):
    edges = list(combinations(range(size), 2))
    rows = []
    for omitted, (a, b) in table.items():
        c, d = sorted(set(range(size)) - set(omitted) - {a, b})
        rows.append([int(e in (pair(a,c), pair(a,d))) - int(e in (pair(b,c), pair(b,d)))
                     for e in edges])
    if reverse:
        rows.reverse()
        rows.append([0]*(len(edges)-1) + [1])
    else:
        rows.append([1] + [0]*(len(edges)-1))
    p, U = diagonalize(rows)
    rank, order = len(p), lcm(*p)
    for row in rows:
        images = [sum(a*b for a,b in zip(row,col)) for col in zip(*U)]
        assert all(x % d == 0 for x,d in zip(images,p))
        assert not any(images[rank:])
    for choice in product(*(range(d) for d in p)):
        phases = [sum(a*j*(order//d) for a, j, d in zip(row, choice, p)) % order
                  for row in U]
        g = gcd(order, *phases)
        yield order//g, {e: (a//g, tuple(row[rank:]))
                         for e, a, row in zip(edges, phases, U)}


def mul(N, a, b):
    return ((a[0]+b[0]) % N, tuple(x+y for x, y in zip(a[1], b[1])))


def forbidden(N, v, size):
    # Prune only when a forbidden equality holds on the whole torus.
    def z(i, j):
        return v[pair(i, j)]
    for i in range(size):
        if len({z(i, j) for j in range(size) if i != j}) < size-1:
            return True
    for a,b,c,d in combinations(range(size),4):
        if len({mul(N,z(a,b),z(c,d)), mul(N,z(a,c),z(b,d)),
                mul(N,z(a,d),z(b,c))}) < 3:
            return True
    return False


def five_options(reverse):
    # All 6^5 choices; reuse the direction test up to S_5.
    V = set(range(5))
    cache = {}
    for bases in product(*(list(combinations(sorted(V-{i}),2)) for i in range(5))):
        table = {(i,): base for i,base in enumerate(bases)}
        if not possible(table, 5):
            continue
        if bases not in cache:
            ok = any(not forbidden(N, v, 5) for N,v in branches(table, 5, reverse))
            for p in permutations(range(5)):
                key = tuple(pair(p[a], p[b]) for a,b in (bases[p.index(i)] for i in range(5)))
                cache[key] = ok
        if cache[bases]:
            yield bases


def six_tables(reverse):
    # The three all-marked five-sets omit vertices 0, 1 and 2 respectively.
    options = list(five_options(reverse))
    assert len(options) == 924
    print("Five-point labelled tables after pruning", len(options))
    def extend(i, bases):
        B = sorted(set(range(6))-{i})
        return {pair(i,j): pair(B[a],B[b]) for j,(a,b) in zip(B,bases)}
    def orbit_min(table, group):
        return min(tuple(sorted((pair(p[i],p[j]), pair(p[a],p[b]))
                                for (i,j),(a,b) in table.items())) for p in group)
    H = [p for p in permutations(range(6)) if max(p[:3]) < 3]
    H0 = [p for p in H if p[0] == 0]
    second = [extend(1, v) for v in options]
    third = {}
    for v in options:
        w = extend(2,v)
        third.setdefault((w[0,2],w[1,2]), []).append(w)
    seen = set()
    for v in options:
        x = extend(0,v)
        if orbit_min(x,H0) != tuple(sorted(x.items())):
            continue
        for y in second:
            if x[0,1] != y[0,1] or not possible(x | y,6):
                continue
            for z in third.get((x[0,2], y[1,2]), []):
                table = x | y | z
                assert len(table) == 12
                if possible(table,6):
                    seen.add(orbit_min(table,H))
    return sorted(seen)


def shorten(v):
    # Unimodular column shears. Centring is for choosing the shear only.
    U = [list(t) for a,t in v.values()]
    def dot(a,b):
        return len(a)*sum(i*j for i,j in zip(a,b)) - sum(a)*sum(b)
    while True:
        columns = list(zip(*U))
        choices = []
        for i,a in enumerate(columns):
            for j,b in enumerate(columns):
                if i != j:
                    q = (2*dot(a,b)+dot(b,b)) // (2*dot(b,b))
                    delta = q*q*dot(b,b)-2*q*dot(a,b)
                    if delta < 0:
                        choices.append((delta,i,j,q))
        if not choices:
            return {e:(v[e][0],tuple(row)) for e,row in zip(v,U)}
        _,i,j,q = min(choices)
        for row in U:
            row[i] -= q*row[j]


def equations(N, v, reverse, size=6):
    k = len(v[0,1][1])
    assert (size == 6 and k in (2,3)) or (size == 5 and k == 4)
    def z(i,j):
        return v[pair(i,j)]
    def poly(terms):
        # Clear one COMMON Laurent monomial over the entire polynomial.
        lows = list(map(min,zip(*(exps for sign,(phase,exps) in terms))))
        def string(sign,a,t):
            return sign+'w^'+str(a)+''.join(
                '*x%d^%d' % (i,x-y) for i,(x,y) in enumerate(zip(t,lows)) if x>y)
        return ''.join(string(sign,a,t) for sign,(a,t) in terms).lstrip('+')
    def diff(x,y):
        return poly([('+',x),('-',y)])
    def side(a,b,c,d):
        return [mul(N,mul(N,i,j),l) for i in (z(a,c),z(c,d))
                for j in (z(a,b),z(b,c)) for l in (z(a,d),z(b,d))]
    eq = [{1:'w-1',2:'w+1',3:'w^2+w+1',4:'w^2+1',6:'w^2-w+1'}[N]]
    neq = {'x%d'%i for i in range(k)}
    for i in range(size):
        for j,l in combinations(sorted(set(range(size))-{i}),2):
            neq.add(diff(z(i,j),z(i,l)))
    for a,b,c,d in combinations(range(size),4):
        if reverse:
            a,b,c,d = c,d,a,b
        terms = side(a,b,c,d) + side(a,b,d,c)
        eq.append(poly([('-' if i.bit_count()%2 else '+', term)
                        for i,term in enumerate(terms)]))
        products = (mul(N,z(a,b),z(c,d)),mul(N,z(a,c),z(b,d)),mul(N,z(a,d),z(b,c)))
        for x,y in combinations(products,2):
            neq.add(diff(x,y))
    return ','.join(eq), ','.join(sorted(neq,key=lambda a:(len(a),a)))


HEADER = """
ring r=0,(w,x0,x1,x2),dp;
option(redSB);
ideal A,B;
proc verify827(ideal a,ideal b,int no){
  ideal f=std(a);
  int i;
  poly p;
  for(i=1;i<=size(b);i++){
    if(f[1]==1){break;}
    p=reduce(b[i],f);
    if(p==0){f=ideal(1);break;}
    if(deg(p)>0){
      f=std(quotient(f,ideal(p)));
    }
  }
  if(f[1]==1){"proved "+string(no);}
  else{"unresolved "+string(no);f;}
}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--reverse',action='store_true',
                        help='Change the direction normalisation, row order and determinant pivots')
    reverse = parser.parse_args().reverse
    tables = six_tables(reverse)
    assert len(tables) == 740
    count, stats, calls = 0, Counter(), []
    for labels in tables:
        for N,v in branches(dict(labels),6,reverse):
            count += 1
            if forbidden(N,v,6):
                continue
            stats[N,len(v[0,1][1])] += 1
            eq,neq = equations(N,shorten(v),reverse)
            calls.append('A='+eq+'; B='+neq+'; verify827(A,B,%d);'%len(calls))
    assert (count,len(calls)) == (6812,356)
    print("Six-point orbits, tori, survivors",len(tables),count,len(calls),flush=True)
    print(sorted(stats.items()),flush=True)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)/'directions.sing'
        path.write_text(HEADER+'\n'.join(calls)+'\nquit;\n')
        out = subprocess.check_output(['Singular','-q',str(path)],text=True,stderr=subprocess.STDOUT)
        errors = [line for line in out.splitlines() if not line.startswith('proved ')]
        if errors:
            raise RuntimeError(errors[:12])
        assert out.splitlines() == ['proved %d'%i for i in range(len(calls))]
    print("All direction ideals excluded over characteristic zero.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    main()
