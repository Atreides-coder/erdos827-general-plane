"""Hyperplane sections for full pentads. Python 3.13, python-flint 0.9, Singular."""
from itertools import combinations
import re
import subprocess
import flint
from Erdos827FullPentad import cases, equations, pair

cuts = """
2483,5641,4523,6992,8863 69,5398,7342,1542,7449
4754,6070,6060,8780,8376 6130,7578,8022,7562,4709
2964,3635,3364,3990,2880 1261,9185,8523,2877,6497
1787,7187,189,6936,7098 9139,2498,8820,8582,659
4266,9969,9595,2469,9717 3980,9535,7063,3978,6464
1421,616,5587,5045,5230 2333,4190,7678,9370,8404
397,8790,7096,3467,9766 128,6842,6876,9328,2810
3081,685,7644,2965,277 5010,9522,8947,5602,2481
2126,3889,2519,5499,9745 6800,2787,4954,4921,3842
""".split()
R=flint.fq_default_poly_ctx(10009,12)
F=R.base_field()
assert F.gen()**12 == F(-11)
deg=[0,0,13,21,21,30,16,14,8,21,40]

def data():
    for n,(t,N,v) in enumerate(cases()):
        if n==10:
            assert all(t[i]==pair((i+1)%5,(i+2)%5) for i in range(5)) and N==1
            # Free diagonals v_i=z_{i,i+2}, v_0=1.
            v={}
            for i in range(5):
                v[pair(i,(i+2)%5)]=(0,tuple(int(j==i) for j in range(1,5)))
                v[pair(i,(i+1)%5)]=(0,tuple(int(j in ((i-1)%5,(i+2)%5))-int(i==j) for j in range(1,5)))
        yield t,N,v

def run(code):
    out=subprocess.run(['Singular','-q'],input=code+'\nquit;\n',text=True,
                        stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True).stdout
    assert '?' not in out and '//' not in out, out[:800]
    return out.splitlines()

def base(n,N,v):
    a,b=equations(N,v,False,5)
    code=f'''LIB "elim.lib";option(redSB);
    ring r=0,(w,x0,x1,x2,x3),dp;
    ideal A={a};ideal B={b};int i;int j;poly p;ideal h;
    '''
    if n==10:
        code+='''
        h=w-1;
        list fac;
        for(i=2;i<=6;i++){
          fac=factorize(A[i]);
          p=fac[1][2];
          if(reduce(A[i],std(ideal(p*fac[1][3])))!=0 || deg(p*fac[1][3])!=deg(A[i])){"?";}
          for(j=1;j<=size(B);j++){if(reduce(B[j],std(ideal(p)))==0){break;}}
          if(j>size(B)){"?";}
          h=h,fac[1][3];
        }
        '''
    else:
        code+='h=A;'
    code+='''
    h=std(h);
    for(i=1;i<=size(B);i++){
      if(h[1]==1){break;}
      p=reduce(B[i],h);
      if(p==0){h=ideal(1);break;}
      if(deg(p)>0'''+(' && dim(std(h+ideal(p)))>=1' if n==10 else '')+'''){
        h=std(sat(h,ideal(p)));
      }
    }
    dim(h);for(i=1;i<=size(h);i++){deg(h[i]);}string(h);
    '''
    d,*degrees,G=run(code)
    assert int(d)==(1 if n>=2 else -1)
    assert "/" not in G
    return G,degrees

def cut(G,degrees,n,side):
    c=cuts[2*(n-2)+side].split(',')
    L='+'.join(a+'*'+b for a,b in zip(c,['x0','x1','x2','x3','1']))
    code=f'''option(redSB);
    ring r=10009,(w,x0,x1,x2,x3),dp;
    ideal t={G};poly L={L};ideal h=std(t+ideal(L));
    ideal top=t+ideal(L);int k;
    for(k=1;k<=size(t);k++){{deg(t[k]);}}
    for(k=1;k<=size(top);k++){{top[k]=jet(top[k],deg(top[k]))-jet(top[k],deg(top[k])-1);}}
    dim(std(top));vdim(h);
    ring s=10009,(w,x0,x1,x2,x3),lp;
    ideal e=fglm(r,h);
    size(e);for(k=1;k<=5;k++){{string(e[k]);}}
    '''
    output=run(code)
    assert output[:len(degrees)]==degrees
    a,b,c,*polys=output[len(degrees):]
    assert (int(a),int(b),int(c))==(0,deg[n],5),(n,a,b,c)
    def parse(s):
        out=R(0)
        parts=re.findall(r'[+-]?[^+-]+',s)
        assert ''.join(parts)==s
        for term in parts:
            m=re.fullmatch(r'([+-]?)(?:(?:(\d+)\*)?x3(?:\^(\d+))?|(\d+))',term)
            sign,k,d,a=m.groups()
            out+=(-1 if sign=='-' else 1)*(R(int(a)) if a else int(k or 1)*R.gen()**int(d or 1))
        return out
    f=parse(polys[0])
    assert f.degree()==deg[n]
    args=[None]*4
    for name,s in zip(['x2','x1','x0','w'],polys[1:]):
        assert s.startswith(name)
        args[['x0','x1','x2','w'].index(name)]=-parse(s[len(name):] or '0')
    sol=f.roots()
    assert len(sol)==deg[n]
    for t,m in sol:
        assert m==1
        yield [a(t) for a in args[:3]]+[t,args[3](t)]

def getpts(t,N,v,args):
    z={}
    for (i,j),(s,e) in v.items():
        h=args[-1]**s
        for a,b in zip(args,e):
            assert a!=0
            h*=a**b
        z[i,j]=z[j,i]=h
    assert args[-1]==(1 if N==1 else -1)
    for i,(a,b) in enumerate(t):
        c,d=sorted(set(range(5))-{i,a,b})
        assert z[a,c]*z[a,d]==z[b,c]*z[b,d],(i,t)
    pts=[(F(0),F(0)),(F(1),F(1))]
    for i in range(2,5):
        q=(z[0,1]-z[1,i])/(z[0,i]-z[1,i])
        pts.append((z[0,i]*q/z[0,1],q))
    for i,j in combinations(range(5),2):
        assert (pts[i][0]-pts[j][0])/(pts[i][1]-pts[j][1])==z[i,j]/z[0,1]
    for i in range(5):
        assert len({z[i,j] for j in range(5) if j!=i})==4
    for a,b,c,d in combinations(range(5),4):
        assert len({z[a,b]*z[c,d],z[a,c]*z[b,d],z[a,d]*z[b,c]})==3
    return pts

def main():
    import sys
    with open(sys.argv[1],'w') as out:
        for n,(t,N,v) in enumerate(data()):
            G,degrees=base(n,N,v)
            if n<2:continue
            for side in range(2):
                print(n,side,deg[n],flush=True)
                for args in cut(G,degrees,n,side):
                    pts=getpts(t,N,v,args)
                    print(n,side,*[int(x) for p in pts for a in p for x in a.to_list()],file=out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Keep assertions enabled")
    main()
