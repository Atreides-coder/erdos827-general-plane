from Erdos827StarShort import *
from flint import nmod_mpoly_ctx
ZXY=nmod_mpoly_ctx.get(('u','v','y'),p)
def image(f,a=18743,b=53820):
    vals={(i,j,l):int(z)%p for (i,j,k,m,l),z in f.terms()}
    return ZXY.from_dict(vals).compose(s,a*s+b,t)
class Slice(Tight):
    def __init__(self,i):
        super().__init__(i)
        self.recache={};self.modcache={};self.pcache={}
    def exact(self,k,z):
        ky=(k,z)
        if ky not in self.recache:self.recache[ky]=super().exact(k,z)
        return self.recache[ky]
    def image(self,e,z):
        if (e,z)not in self.pcache:
            f=self.at(e,*samples[z])
            self.pcache[e,z]=image(f)if f else None
        return self.pcache[e,z]
    def modres(self,k,z):
        if (k,z)in self.modcache:return self.modcache[k,z]
        a,b=k
        A,B=(self.image(e,z)for e in k)
        if not A or not B:return ur([])
        if A.degrees()[1]!=self.d[a]or B.degrees()[1]!=self.d[b]:return ur([])
        r=A.resultant(B,1);assert not r or r.degrees()[1]==0
        q=aspoly(r)
        self.modcache[k,z]=q
        return q
    def first(self,E):
        kk=list(C(sorted(E),2))
        choices=sorted(self.choices(E,0,24))
        for w,k,z in choices:
            if w>700000:break
            if not self.modres(k,z):continue
            yield w,k,z
    def prove(self,E):
        z0=Z0;hist=[]
        for w,k,z in self.first(E):
            z0=self.exact(k,z)
            assert z0
            s0=aspoly(image(z0))
            if s0.degree()!=z0.total_degree():continue
            done=(k,z)
            hist=[(k,z)]
            if not s0.degree():return hist,None
            for z in (24,25,26):
                for k in C(sorted(E),2):
                    q=self.modres(k,z)
                    if not q:continue
                    d=s0.gcd(q)
                    if d.degree()<s0.degree():hist.append((k,z))
                    s0=d
                    if not s0.degree():return hist,None
            return None,(s0.degree(),str(s0)[:80],w)
        return None,('empty',)
    def test(self,E,H):
        k,z=H[0]
        assert k in C(sorted(E),2)
        q=self.exact(k,z)
        assert q
        h=image(q);assert h and h.degrees()[1]==0
        m=aspoly(h)
        assert m.degree()==q.total_degree()
        for k,z in H[1:]:
            assert k in C(sorted(E),2)
            m=m.gcd(self.modres(k,z))
        assert m.degree()==0
def dump(h):return [[[label(e)for e in k],j]for k,j in h]
def unpack(v):return [(tuple(tuple(tuple(map(int,t))for t in e.split(':'))for e in k),z)for k,z in v]
ROOM=Path('Erdos827StarTables/827slope')
def run0(i):
    ROOM.mkdir(exist_ok=True)
    A=Slice(i);L=samplelist(i)
    t0=perf_counter();D=defaultdict(list)
    print('testing',i,len(L),flush=True)
    with (ROOM/('%02d'%i)).open('w')as f:
        for q,j in enumerate(L):
            E=trials(i)[j]
            h,why=A.prove(E)
            if h is not None:
                print(json.dumps([j,dump(h)],separators=(',',':')),file=f)
            else:D[why[0]].append(j)
            if (q+1)%200==0:print('running',i,q+1,len(A.recache),sum(map(len,D.values())),round(perf_counter()-t0,2),flush=True)
    print('done',i,'exacts',A.total,'fail',sum(map(len,D.values())),{k:(len(r),r[:6])for k,r in D.items()},round(perf_counter()-t0,2),flush=True)
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):run0(i)
