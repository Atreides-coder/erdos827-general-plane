"""Set covers on two rational mirrors. X, Y have different supporting circles."""
from Erdos827MirrorBase import *
from Erdos827PoleMasks import group,hit,ALL,vs
def initial(n,x,y):
    E=table(n);dx,dy=x[:2],y[:2];rx=E[tri(*x)];ry=E[tri(*y)]
    return hit(*x)|hit(*y)|(hit(*dx,*dy)if rx==ry else 0)
def cover(n,x,y,maxM=1,maxN=1,hasM=False,allow=',',cross='all'):
    E=table(n);dx,dy=x[:2],y[:2];rx=E[tri(*x)];ry=E[tri(*y)]
    A=[e for e in edges if e!=dx]
    B=[e for e in edges if e!=dy]
    auto=initial(n,x,y)
    for a,b in [((),())]+([]if cross=='none' else [(k,h)for k in A for h in B if (k!=h or not hasM) and (cross!='meet'or bool(set(k)&set(h)))]):
        todo=ALL^(auto|(hit(*a,*b)if a else 0))
        if not todo:raise AssertionError
        data={}; pot=defaultdict(list)
        for i in range(5):
            for s0,t0,q in ([(e,b if e==a else (),None)for e in A]+[((),e,None)for e in B if e!=b]+
                             [(dx if r==rx else (),dy if r==ry else (),r)for r in set(E.values())if i in dx and i in dy]):
                if s0 and i not in dx and i not in s0:continue
                if t0 and i not in dy and i not in t0:continue
                M=((i,sum(s0)-i),)if s0 and i in s0 else ()
                N=((i,sum(t0)-i),)if t0 and i in t0 else ()
                if M and not maxM or N and not maxN:continue
                m=group(hit(*e,i) for e in (s0,t0) if e)
                if q:m|=group(hit(*v)for v in vs if i in v and E[v]==q)
                m&=todo
                if not m:continue
                key=i,s0,t0,q
                data[key]=m,M,N
                for z in range(10):
                    if m>>z&1:pot[1<<z].append(key)
        def dfs(t,seen=(),M=(),N=()):
            if not t:
                if hasM and not (M or N): return
                yield (a,b),M,N,seen;return
            pos=min((1<<z for z in range(10)if t>>z&1),key=lambda r:len(pot[r]))
            for op in pot[pos]:
                i,u,v,r=op
                if any(i==j or u and u==k or v and v==l or r and r==s for j,k,l,s in seen):continue
                m,Mi,Ni=data[op]
                if len(Mi)+len(M)>maxM or len(Ni)+len(N)>maxN:continue
                yield from dfs(t&~m,seen+(op,),M+Mi,N+Ni)
        yield from dfs(todo)
def scan():
    for x,y in C(mirrorlabels(13),2):
        print(x,y,initial(13,x,y).bit_count())
        for q in (0,1):
            c=Counter()
            for z in cover(13,x,y,q,q,bool(q)):
                (a,b),M,N,s=z
                t=('P'if a and a==b else 'u'if a else '-',len(M),len(N))
                if sum(c.values())<1: print('eg',z)
                c[t]+=1
            print(c)
if __name__=='__main__':scan()
