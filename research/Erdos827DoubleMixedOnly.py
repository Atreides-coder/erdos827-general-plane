"""All six formerly good four-sets extended without any four-point witness.
Dependencies: python-flint, Erdos827DoubleExtension and the two verified bases.
Modular nonvanishing witnesses for characteristic-zero conclusions, not a grid test.
"""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from flint import nmod_poly, nmod_mpoly_ctx, nmod_mat, fmpz
import Erdos827DoubleExtension as ex

if not __debug__:
    raise RuntimeError("Assertions required")

places = {
    665: [(1000000007,516185277), (1000000009,844062220), (10009,5604),
          (10037,7904), (10061,6793), (10061,4520), (10177,7267)],
    677: [(1000000007,877807898), (1000000009,755913868), (10061,7972),
          (10067,8998), (10069,3654), (10093,8777)],
}

def setup(p,s):
    assert fmpz(p).is_prime()
    ex.p,ex.root=p,s
    assert ex.cv(ex.f)==0 and ex.cv(ex.f.derivative())!=0
    pts=[(int(ex.cv(a)),int(ex.cv(b))) for a,b in ex.pts]
    assert all(len(set(t))==6 for t in zip(*pts))
    radii={}
    for a,b,c in combinations(range(6),3):
        x,y=pts[a]; u,v=pts[b]; g,h=pts[c]
        area=(x-u)*(h-v)-(y-v)*(g-u)
        radii[a,b,c]=-(x-u)*(y-v)*(g-u)*(h-v)*(x-g)*(y-h)*pow(area**2,-1,p)%p
    assert len(set(radii.values()))==len(ex.classes)
    assert 0 not in radii.values()
    return pts,radii

def split_centers(pts,radii,p,seed):
    # Centers in isotropic coordinates for prescribed squared radius.
    old,new=seed
    assert 6 not in old and new[2]==6
    r=radii[old]
    x,y=pts[new[0]]; u,v=pts[new[1]]
    d=(1-4*r*pow((x-u)*(y-v),-1,p))%p
    if not d or pow(d,(p-1)//2,p)!=1:return []
    h=int(fmpz(d).sqrtmod(p))
    assert (h*h-d)%p==0
    answer=[]
    for z in (h,-h):
        l=(1+z)*pow(2,-1,p)%p
        X,Y=(x+l*(u-x))%p,(y+(1-l)*(v-y))%p
        assert (x-X)*(y-Y)%p==(u-X)*(v-Y)%p==r
        answer.append((X,Y,r))
    assert answer[0]!=answer[1]
    return answer

def circle_test(pts,radii,p,seed,center,rows):
    # X(t)=(h+t,k+r/t). The t^2 factors in the denominators of
    # numerator and squared area cancel. Every new entry has degree <=4.
    h,k,r=center
    t=nmod_poly([0,1],p)
    tab={a:(nmod_poly([v],p),nmod_poly([1],p)) for a,v in radii.items()}
    for i,j in combinations(range(6),2):
        a,b=pts[i]; c,d=pts[j]
        x=t+(h-a); y=(k-b)*t+r
        u=t+(h-c); v=(k-d)*t+r
        tab[i,j,6]=(-x*y*u*v*((a-c)*(b-d)%p),(x*v-y*u)**2)
    def eq(A,B):
        N,D=tab[A]; n,d=tab[B]
        return N*d-n*D
    assert not eq(*seed)
    endpoints=[((pts[i][0]-h)%p,i) for i in seed[1][:2]]
    assert all(u for u,i in endpoints)
    g=nmod_poly([],p)
    for row in rows:
        if seed in row:continue
        window=nmod_poly([1],p)
        for A,B in row:
            F=eq(A,B)
            degree=8 if 6 in A and 6 in B else 4
            assert F.degree()<=degree
            # Only use rows of full prescribed degree, nonzero at 0.
            if F.degree()!=degree or not F[0]:
                window=nmod_poly([],p)
                break
            for u,i in endpoints:
                if (i in A and 6 in A) or (i in B and 6 in B):
                    # A forced double zero at the moving old endpoint.
                    F,rem=divmod(F,(t-u)**2)
                    assert not rem
            window*=F
        g=g.gcd(window)
        if g.degree()==0:return True
    return False

def pure_test(pts,p):
    # Columns are homogeneous monomials x^a y^b z^(12-a-b).
    ctx=nmod_mpoly_ctx.get(('x','y'),p)
    x,y=ctx.gens()
    def frac(i,j):
        a,b=pts[i]; c,d=pts[j]
        return -(x-a)*(x-c)*(y-b)*(y-d)*(a-c)*(b-d),((x-a)*(y-d)-(x-c)*(y-b))**2
    cols=[(a,b) for a in range(13) for b in range(13-a)]
    assert len(cols)==91
    def block(i,j,k,l):
        u,v=frac(i,j); w,z=frac(k,l)
        E=(u*z-v*w).to_dict()
        assert all(a+b<=6 for a,b in E)
        return [[int(E.get((a-m,b-n),0)) for a,b in cols]
                for m,n in cols if m+n<=6]
    options=[[block(4,5,i,j),block(i,4,j,5),block(j,4,i,5)]
             for i,j in combinations(range(4),2)]
    stats=Counter()
    for choices in product(range(3),repeat=6):
        # With no diagonal comparisons, the six arrows force a mark.
        # Six diagonal comparisons force three observers on a single chord.
        count=choices.count(0)
        if count in (0,6):continue
        rows=[row for V,k in zip(options,choices) for row in V[k]]
        assert len(rows)==168
        rank=nmod_mat(rows,p).rank()
        assert rank==79,(choices,rank)
        stats[count]+=1
    assert sum(stats.values())==664
    return dict(sorted(stats.items()))

def main():
    systems=list(ex.dp.systems(False))
    for no,ps in places.items():
        path=Path(__file__).with_name(f'Erdos827Double{no}.txt')
        ex.setup(no,path.read_text().strip(),systems)
        ex.check_real()
        assert ex.good==[(i,j,4,5) for i,j in combinations(range(4),2)]
        rows=[]
        for w in ex.good:
            row=[]
            for a,b in combinations(combinations(w+(6,),3),2):
                if len(set(a)&set(b))!=1:continue
                if 6 not in b:a,b=b,a
                assert 6 in b
                row.append((a,b))
            assert len(row)==15
            rows.append(row)
        left={item for row in rows for item in row if 6 not in item[0]}
        assert len(left)==72
        for p,s in ps:
            pts,radii=setup(p,s)
            done=set()
            for seed in sorted(left):
                centers=split_centers(pts,radii,p,seed)
                if centers and all(circle_test(pts,radii,p,seed,O,rows) for O in centers):
                    done.add(seed)
            left-=done
            print(no,p,s,'seeds',len(done),'remaining',len(left),flush=True)
        assert not left
        for p,s in ps[:2]:
            pts,_=setup(p,s)
            print(no,p,'pure, rank 79',pure_test(pts,p),flush=True)

if __name__=='__main__':
    main()
