"""Projective square classes in the 13 point problem.
Generates a finite CSP asserting that all private ranks are at least 3
(mixed case) or 2 (pure case). Needs python-sat. Run without arguments for
all checks or with --export DIR to obtain DIMACS files for external solving.
"""
import argparse
from itertools import combinations as C
from pathlib import Path
from pysat.solvers import Cadical195
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF

def triples(Q):
    return [(Q[0],x,*[i for i in Q[1:] if i!=x]) for x in Q[1:]]

def formula(n,pure):
    S=CNF()
    V=IDPool()
    add=S.append
    v=V.id
    N=range(n)
    def eq(i,j,k):
        assert j!=k and i!=j and i!=k
        return v((i,min(j,k),max(j,k)))
    for i in N:
        R=[j for j in N if i!=j]
        for a,b,c in C(R,3):
            x,y,z=eq(i,a,b),eq(i,b,c),eq(i,c,a)
            for p,q,r in [(x,y,z),(y,z,x),(z,x,y)]:add([-p,-q,r])
        first=[v((i,j)) for j in R]
        for j,f in zip(R,first):
            E=[eq(i,j,k)for k in R if k<j]
            add([f]+E)
            for e in E:add([-f,-e])
        if pure:
            S.extend(CardEnc.atleast(first,3,vpool=V,encoding=EncType.seqcounter).clauses)
            S.extend(CardEnc.atmost(first,4,vpool=V,encoding=EncType.seqcounter).clauses)
        else:
            S.extend(CardEnc.equals(first,4,vpool=V,encoding=EncType.seqcounter).clauses)
        if not i:
            if pure:
                for x,y in zip(first,first[1:]):add([x,-y])
                for j in R[:-1]:
                    for k,l in C([h for h in R if h<j],2):
                        add([-eq(i,j,l),-eq(i,j+1,k),-v((i,k)),-v((i,l))])
            else:
                for j in R:
                    add([v((i,j)) if j<=4 else -v((i,j))])
                    if j>4 and j+1<n:
                        for k,l in C(range(1,5),2):add([-eq(i,j,l),-eq(i,j+1,k)])
    markers={}
    if not pure:
        for i,j in C(N,2):
            R=[k for k in N if k!=i and k!=j]
            for T in C(R,3):
                L=[eq(z,x,y)for x,y in C(T,2)for z in(i,j)]
                add(L+[eq(i,j,k) for k in T])
                add(L+[eq(j,i,k) for k in T])
        for Q in C(N,4):
            var=markers[Q]=v(Q)
            pairs=[]
            for a,b,c,e in triples(Q):
                p=v((Q,b));pairs.append(p)
                for L in [eq(a,c,e),eq(b,c,e),eq(c,a,b),eq(e,a,b)]:add([-p,L])
            add([-var]+pairs)
            for h in N:
                if h in Q:continue
                add([var]+[eq(h,x,y)for x,y in C(Q,2)])
            if Q==(1,2,3,4):add([pairs[0]])
    for W in C(N,5):
        L=[] if pure else [markers[Q] for Q in C(W,4)]
        for i in W:
            R=[j for j in W if j!=i]
            pv=v((i,W));L.append(pv);piv=[]
            for a,b,c,e in triples(R):
                p=v((W,i,b));piv.append(p)
                for h in [eq(a,i,b),eq(b,i,a),eq(c,i,e),eq(e,i,c)]:add([-p,h])
            add([-pv]+piv)
            if pure:
                for a,b,c,d in triples(R):
                    x,y=eq(i,a,b),eq(i,c,d)
                    add([-pv,-x,y]);add([-pv,x,-y])
            else:
                add([-pv]+[eq(i,x,y)for x,y in C(R,2)])
                for a in R:
                    H=[j for j in R if j!=a]
                    add([-pv,-eq(i,H[0],H[1]),-eq(i,H[0],H[2]),eq(i,a,H[0])])
        add(L)
    return S

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',type=Path)
    parser.add_argument('--max',type=int,default=13)
    parser.add_argument('--min',type=int,default=5)
    parser.add_argument('--mode',choices=['mixed','pure','both'],default='both')
    args=parser.parse_args()
    if args.export:args.export.mkdir(parents=True,exist_ok=True)
    for pure,label in [(True,'pure'),(False,'mixed')]:
        if args.mode not in ('both',label):continue
        for n in range(max(8 if pure else 5,args.min),args.max+1):
            F=formula(n,pure)
            if args.export:
                F.to_file(str(args.export/f'{label}{n}.cnf'));continue
            with Cadical195(bootstrap_with=F.clauses) as solver:
                res=solver.solve()
                print(label,n,F.nv,len(F.clauses),'SAT' if res else 'UNSAT',solver.accum_stats()['conflicts'],flush=True)
                if res:raise ValueError('model survives')
