"""Certify the extra contacts at coalesced anchors in characteristic zero."""
from Erdos827Isolated import *
import subprocess
def singular(i):
    m=M[i]
    setup=r"""
LIB "primdec.lib";
ring K=(0,b,e,f),(x,y,u,v),dp;
option(redSB);option(redTail);
ideal U=1+e,b+f,0,1+b,x,x;
ideal V=1+1/e,1/b+1/f,0,1+1/b,y,y;
proc mark(int i,int j,int a,int c){
 return((U[a]-U[i])*(U[a]-U[j])*(V[c]-V[i])*(V[c]-V[j])-(U[c]-U[i])*(U[c]-U[j])*(V[a]-V[i])*(V[a]-V[j]));
}
proc n(int i,int j){return((U[i]-U[j])*(V[i]-V[j]));}
proc r(int i,int j,int l){return(n(i,j)*n(j,l)*n(l,i));}
proc d(int i,int j,int l){
 return(((U[i]-U[l])*(V[j]-V[l])-(V[i]-V[l])*(U[j]-U[l]))^2);
}
proc cf(poly P,int a,int c){
 int k;
 for(k=1;k<=a;k++){P=diff(P,u)/k;}
 for(k=1;k<=c;k++){P=diff(P,v)/k;}
 return(subst(subst(P,u,0),v,0));
}
ideal J;
poly P,Q,A,B,C,D,E,F;
"""
    def args(x):return ','.join(str(t+1)for t in x)
    def eq(e):
        a,b=obase(e)
        if len(b)==2:return 'mark('+args(sorted(a)+sorted(b))+')'
        a,b=map(args,e)
        return 'r('+a+')*d('+b+')-r('+b+')*d('+a+')'
    setup+='J=std(sat(ideal('+','.join(map(eq,zmarks(m)[1:]))+'),ideal(n(5,1)*n(5,2)*n(5,3)*n(5,4))));\n'
    setup+='if(reduce(1,J)==0){print("collapsed");}\n'
    seed,j,A0=next(first(m))
    cases=[]
    for l,h in action(m):
        kind,U=rem(m,l,h,seed,j)
        if kind!='extra':continue
        for a,p0 in enumerate(A0):
            n=0
            while not U(proj(p0)):
                U=U//nmod_poly([-proj(p0),1],p)
                n+=1
            if n==0:continue
            F,G=sorted(recs(m,l,h),key=lambda r:r.wt[a])
            ab=(F.wt[a],G.wt[a])
            assert ab in [(1,1),(1,2),(2,2)]
            setup+='U[6]=U[%s]+u;V[6]=V[%s]+v;\n'%(a+1,a+1)
            setup+='P='+eq(F.edge)+';Q='+eq(G.edge)+';\n'
            if ab==(1,1):
                setup+='A=cf(P,1,0);B=cf(P,0,1);D=cf(Q,1,0);E=cf(Q,0,1);\n'
                cond=['A*E-B*D']
            elif ab==(1,2):
                setup+='A=cf(P,1,0);B=cf(P,0,1);D=cf(Q,2,0);E=cf(Q,1,1);F=cf(Q,0,2);\n'
                cond=['A^2*F-A*B*E+B^2*D']
            else:
                setup+='A=cf(P,2,0);B=cf(P,1,1);C=cf(P,0,2);D=cf(Q,2,0);E=cf(Q,1,1);F=cf(Q,0,2);\n'
                cond=['A*F-C*D','A*E-B*D','B*F-C*E'] if n==2 else ['(A*F-C*D)^2-(A*E-B*D)*(B*F-C*E)']
            assert n==1 or n==2 and ab==(2,2)
            for t in cond:setup+='if(reduce('+t+',J)!=0){print("fail '+str((i,l,h,a,n,ab))+'");}\n'
            cases.append((l,h,a,n))
    setup+='print("done");quit;\n'
    if cases:
        ans=subprocess.run(['Singular','--no-rc','-q'],input=setup,capture_output=True,text=True)
        assert ans.returncode==0 and not ans.stderr and ans.stdout.strip()=='done',(i,ans.stderr[:400],ans.stdout[:800])
    return cases
if __name__=='__main__':
    for i in (list(map(int,sys.argv[1:])) or range(len(M))):
        print(i,singular(i),flush=True)

