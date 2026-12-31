"""Shared triangles of two full pentads. Requires Singular and python-flint.
The file of image polynomials is untrusted input. Each polynomial is checked
against the characteristic-zero graph ideal, including the hard large degrees.
"""
import re
import subprocess
from pathlib import Path
from collections import defaultdict,Counter
from itertools import permutations,combinations
import flint
from Erdos827Slices import data,base,pair,F,R,getpts

ring=flint.fmpz_mpoly_ctx.get(('t','u'))
t,u=ring.gens()
def parse(s):
    out=ring.constant(0)
    parts=re.findall(r'[+-]?[^+-]+',s)
    assert ''.join(parts)==s
    for term in parts:
        m=ring.constant(-1 if term.startswith('-') else 1)
        for a in term.lstrip('+-').split('*'):
            if a.isdigit():m*=int(a)
            else:
                assert re.fullmatch(r'[tu](\^\d+)?',a)
                m*=(t if a[0]=='t' else u)**(int(a[2:]) if len(a)>1 else 1)
        out+=m
    return out

def reps(table):
    def tr(p):
        return tuple(pair(p[a],p[b]) for a,b in (table[p.index(i)] for i in range(5)))
    group=[p for p in permutations(range(5)) if tr(p)==table]
    for T in combinations(range(5),3):
        if T==min(tuple(sorted(p[i] for i in T)) for p in group):
            yield T

def fraction(v,i,j,k):
    a,e=v[pair(i,k)]
    b,f=v[pair(i,j)]
    c=[x-y for x,y in zip(e,f)]
    return tuple(('-' if a!=b and s==1 else '')+'1'+''.join(
        '*x%d^%d'%(r,s*h) for r,h in enumerate(c) if s*h>0) for s in (1,-1))

def transform(f,p):
    # Rewrite the equation for labelled vertices p[0],p[1],p[2] in a common frame.
    E={(0,1):(0,0),(0,2):(1,0),(1,2):(0,1)}
    a,b,c=[E[pair(p[i],p[j])] for i,j in [(0,1),(0,2),(1,2)]]
    d={((b[0]-a[0])*i+(c[0]-a[0])*j,(b[1]-a[1])*i+(c[1]-a[1])*j):int(x)
       for (i,j),x in f.to_dict().items()}
    assert len(d)==len(f)
    l,m=map(min,zip(*d))
    sign=1 if d[max(d)]>0 else -1
    return tuple(sorted((i-l,j-m,x*sign) for (i,j),x in d.items()))

def graph(G,v,T):
    i,j,k=T
    a,b=fraction(v,i,j,k)
    c,d=fraction(v,j,i,k)
    return f'''option(redSB);LIB "elim.lib";
    ring r=0,(w,x0,x1,x2,x3,t,u),dp;
    ideal G={G};
    ideal h=std(G+ideal(({a})-t*({b}),({c})-u*({d})));
    int i;poly q;
    for(i=2;i<=5;i++){{
      q=var(i);
      if(dim(std(h+ideal(q)))>=1){{h=std(sat(h,ideal(q)));}}
    }}
    '''

def run(code):
    out=subprocess.run(['Singular','-q'],input=code+'\nquit;\n',text=True,
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True).stdout
    assert '?' not in out,out[:800]
    return out

def degrees(code,form):
    s=run(code+f'''
    dim(h);poly P={form};reduce(P,h)==0;degree(h);
    ideal a=t,u;
    for(i=1;i<=size(h);i++){{a=a,h[i]-jet(h[i],deg(h[i])-1);}}
    dim(std(a));degree(std(a));
    ''')
    assert s.splitlines()[:2]==['1','1'],s
    vals=list(map(int,re.findall(r'// degree .*?= (\d+)',s)))
    assert len(vals)==2
    # If there is no point at infinity at t=u=0 the cone is 0-dimensional.
    assert s.splitlines()[4] in ('0','1'),s
    return vals[0],vals[1] if s.splitlines()[4]=='1' else 0

def main():
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    forms=dict(row.split() for row in Path(__file__).with_name('Erdos827TriangleImages.txt').read_text().splitlines())
    images=defaultdict(list)
    P=dict(enumerate(data()))
    rights={}
    counts=Counter()
    for n,(table,N,v) in P.items():
        G,_=base(n,N,v)
        if n<2:continue
        assert N in [1,2]
        for T in reps(table):
            name=str(n)+''.join(map(str,T))
            if n==8 and name!='8024':continue
            raw=forms.pop(name)
            f=parse(raw)
            assert str(f).replace(' ','')==raw
            code=graph(G,v,T)
            D,b=degrees(code,raw)
            print(name,D,b,f.total_degree(),flush=True)
            if n==8:
                assert f==(t*t+t*u*u-3*t*u+u)*(t*t*u-3*t*u+t+u*u)
                continue
            assert f.content()==1 and len(f.factor()[1])==1 and f.factor()[1][0][1]==1
            if f==t+1:
                assert name in ('2034','7014')
                rights[n]=code
                continue
            assert 0<D-b<2*f.total_degree(),name
            counts[n]+=1
            for p in permutations(range(3)):
                images[transform(f,p)].append((name,p))
    assert not forms
    print('non-right projections',counts,'image multiplicities',Counter(map(len,images.values())))
    for arr in images.values():
        if len(arr)>1:
            assert len(arr)==2 and all(a=='2012' for a,p in arr)
            assert arr[0][1][0]==arr[1][1][0]
    check_rights(P,rights)

RIGHT="""
ring s=(0,u),(w,x0,x1,x2,x3,t),dp;
ideal H=std(imap(r,h));
vdim(H);
ring l=(0,u),(w,x0,x1,x2,x3,t),lp;
ideal K=fglm(s,H);size(K);
for(i=1;i<=6;i++){string(K[i]);}
"""
COAX="""
ring e=(0,u),(x3),dp;
map mm=l,0,0,0,0,x3,0;
ideal B=mm(K);
poly f=B[2];
ideal g=std(ideal(f));
poly v1=-B[4]/(-4*u^6+20*u^5-40*u^4+40*u^3-20*u^2+4*u);
poly v2=-B[3]/(-4*u^7+20*u^6-44*u^5+60*u^4-60*u^3+44*u^2-20*u+4);
poly a=-u*v1;poly d=1-v1;
poly p1=a*d;poly q1=d;poly w1=1-v1*a;
poly p2=u*(x3-v1*v2);poly q2=x3*(x3-v1*v2);poly w2=x3*(u-v1*v2);
ideal I=reduce(ideal(p1*q1,p1*w1,q1*w1,w1*w1,p2*q2,p2*w2,q2*w2,w2*w2),g);
ring g2=(0,u),(X,Y),dp;
map aa=e,X;map bb=e,Y;
ideal K1=aa(I);ideal K2=bb(I);
ideal D=std(ideal(aa(f),bb(f)));
matrix M[4][4];int j;
for(j=1;j<=4;j++){M[1,j]=K1[j];M[2,j]=K1[j+4];M[3,j]=K2[j];M[4,j]=K2[j+4];}
reduce(det(M),D)==0;
"""

def evaluate(row,r,X,val=0):
    # Singular output has only integer coefficients and these variables.
    assert re.fullmatch(r'[0-9ux+*^()\-]+',row)
    return eval(row.replace('^','**'),dict(__builtins__={},u=r,x3=X,
                     x2=F(val),x1=F(val),x0=F(val)))

def lifts(pentad,n,eqs,flip,scalar):
    shared=[0,3,4] if n==2 else [0,1,4]
    if flip:
        shared[1],shared[2]=shared[2],shared[1]
    r=F(-scalar if flip else scalar)
    f=evaluate(eqs[0],r,R.gen())
    sol=f.roots()
    assert f.degree()==len(sol)==5
    for X,m in sol:
        assert m==1
        args=[None]*3+[X,F(-1)]
        for j,row in zip([2,1,0],eqs[1:]):
            a=evaluate(row,r,X)
            b=evaluate(row,r,X,1)
            assert a!=b
            args[j]=-a/(b-a)
        pts=getpts(*pentad,args)
        idx=shared+sorted(set(range(5))-set(shared))
        a,b=pts[idx[0]];c,d=pts[idx[1]]
        yield tuple(((pts[i][0]-a)/(c-a),(pts[i][1]-b)/(d-b)) for i in idx)

def good_window(pts):
    radii={}
    for T in combinations(range(7),3):
        (a,b),(u,v),(x,y)=[pts[i] for i in T]
        h=(a-u)*(b-y)-(a-x)*(b-v)
        radii[T]=((a-u)*(b-v)*(a-x)*(b-y)*(u-x)*(v-y),h*h)
    for W in combinations(range(7),5):
        rr=[radii[k] for k in combinations(W,3)]
        if all(b!=0 for a,b in rr) and all(a*d!=c*b for (a,b),(c,d) in combinations(rr,2)):
            return W
    return None

def check_rights(P,rights):
    assert sorted(rights)==[2,7]
    assert P[7][2]=={(0,1):(0,(0,0,0,0)),(0,2):(1,(1,1,0,0)),
        (0,3):(0,(1,0,0,-1)),(0,4):(1,(0,0,0,0)),(1,2):(0,(0,-1,0,0)),
        (1,3):(0,(0,1,1,-1)),(1,4):(0,(1,0,0,0)),(2,3):(0,(1,1,0,-1)),
        (2,4):(0,(0,0,1,0)),(3,4):(0,(0,0,0,1))}
    rows={}
    for n,code in rights.items():
        out=run(code+RIGHT+(COAX if n==7 else '')).splitlines()
        assert out[:3]==['5','6','t+1'] and out[7]=='w+1',out
        rows[n]=out[3:7]
        assert not re.search('x[012]',rows[n][0])
        for j,s in zip([2,1,0],rows[n][1:]):
            assert re.findall(r'x[012]',s)==['x'+str(j)]
            assert s.startswith('x'+str(j)+'+') or re.match(r'^\([0-9u+*^\-]+\)\*x'+str(j)+r'[+-]',s)
        if n==7:
            assert out[8:]==['1'],out
            assert rows[n][2].startswith('(-4*u^6+20*u^5-40*u^4+40*u^3-20*u^2+4*u)*x1+')
            assert rows[n][1].startswith('(-4*u^7+20*u^6-44*u^5+60*u^4-60*u^3+44*u^2-20*u+4)*x2+')
            assert rows[n][3]=='x0+(-u)'
    print('Type 7 determinant vanishes over Q(u)')
    for scalar in (2,5):
        Q=[(n,f,pts) for n in [2,7] for f in [0,1] for pts in lifts(P[n],n,rows[n],f,scalar)]
        assert len(Q)==20 and len({p[:3] for n,f,p in Q})==1
        checked=Counter()
        for (n,f,p),(k,g,q) in combinations(Q,2):
            if n==k and (n==2 or f==g):continue
            assert good_window(p+q[3:]) is not None
            checked[n,k]+=1
        assert checked=={(2,7):100,(7,7):25}
        print('Specialization',scalar,checked)

if __name__=='__main__':
    main()
