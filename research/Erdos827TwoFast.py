"""One simultaneous embedding for the three single-use supports, plus common supports."""
from Erdos827TwoLeft import *
def conflict(Y,ij):
    seen={}
    for i in ij:
        if Y.rec[i].ty!='H':continue
        _,o,k=Y.keys[i]
        if o in seen and k!=seen[o]:return True
        seen[o]=k
    return False
def back(Y):
    r={}
    for d in M:
        for q in C(d,2):
            X,Y0=mark(d,q)
            if Y.eq[X]==Y.eq[Y0]:
                r[d,q]=tuple(sorted(set(d)-set(q)))
    return r
def hyp(Y):
    X=back(Y)
    d=M[1]
    if len(X)==2:return set()
    a,b=[q for e,q in X if e==d]
    assert not set(a)&set(b)
    return {j for j,k in Y.keys.items() if k[0]=='H'and k[1]in (a,b) and set(d)-set(k[1])<=set(k[2])}
class Trim:
    def __init__(self,Y,S):
        self.Y=Y
        self.sig,self.A,self.F=S
        self.memo={}
    def get(self,i,j):
        a=tuple(sorted((i,j)))
        if a not in self.memo:
            h=rem(self.Y,a,self.A,self.F)
            self.memo[a]=nmod_poly([],p)if h is None else h
        return self.memo[a]
    def at(self,ij):
        u=nmod_poly([],p)
        for i,j in C(ij,2):
            u=u.gcd(self.get(i,j))
            if not u.degree():break
        return u
    def single(self,pr=None):
        Y=self.Y
        skip=hyp(Y)
        w1,w2=min(C(Y.win,2),key=lambda a:len(Y.uniq[a[0]])*len(Y.uniq[a[1]]))
        w3,=set(Y.win)-{w1,w2}
        for i in Y.uniq[w1]:
            for j in Y.uniq[w2]:
                if {i,j}&skip or (pr is not None and(i,j)not in pr) or conflict(Y,(i,j)): continue
                g=self.get(i,j)
                if not g.degree():continue
                for l in Y.uniq[w3]:
                    if l in skip or conflict(Y,(i,j,l)):continue
                    u=g.gcd(self.get(i,l))
                    if not u.degree():continue
                    u=u.gcd(self.get(j,l))
                    if u.degree()and Y.status((i,j,l))=='go':yield (i,j,l),u
    def mult(self,pr=None):
        Y=self.Y;skip=hyp(Y)
        for ij,k in Y.duo().items():
            if k!='go' or skip&set(ij) or (pr is not None and ij not in pr)or conflict(Y,ij): continue
            u=self.get(*ij)
            if u.degree():yield ij,u
    def report(self,ij,u):
        Y,A,F=self.Y,self.A,self.F
        rs=[]
        for z,e in u.roots() if u else []:
            for k,a in enumerate(A):
                if proj(a)==int(z):rs.append('old'+str(k))
            r=case(Y,ij[:2],A,F,int(z))
            if r is None:continue
            for b in r:
                x=b[-1]
                if not all(not F[j](proj(x),x[1])for j in ij):continue
                rs.append(resid(A,x))
        if not u:rs.append('inf')
        if not rs:rs.append('?')
        return rs
def exam(m,detail):
    Y=data(m);T0=Trim(Y,next(Y.samples()))
    pr={ij for ij,k,_ in log(m)if k}if '--full'not in sys.argv else None
    print(m,'skip',hyp(Y),'ALL',Y.all,flush=True)
    for f in (T0.mult,T0.single):
        c=Counter()
        for ij,u in f(pr):
            r=T0.report(ij,u)
            c.update(r)
            if detail:print(*ij,u.degree(),*[sym(Y.rec[j])for j in ij],*r,flush=True)
        print(f.__name__,c,flush=True)
if __name__=='__main__':mains(exam)
