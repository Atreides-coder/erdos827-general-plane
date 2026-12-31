// Recheck rational parents and test all complex single-point extensions
// by rational ideal computations in Singular. No finite-field step.
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
const tests=fs.readFileSync('Erdos827DirectTrial.txt','utf8').split('\n').filter(s=>s.startsWith('exact witness')).map(s=>s.slice(14).split(' | ').map(p=>p.split(',').map(BigInt)))
assert.equal(tests.length,4)
const seq=n=>Array.from({length:n},(_,i)=>i)
function C(a,k){return k?a.flatMap((x,i)=>a.length-i<k?[]:C(a.slice(i+1),k-1).map(t=>[x,...t])):[[]]}
function build(P){
 const S=seq(P.length),X=P.map(([a,,w])=>a*(5n/w)),Y=P.map(([,a,w])=>a*(5n/w))
 assert(P.every(t=>5n%t[2]===0n))
 const dist=(a,b)=>(X[a]-X[b])**2n+(Y[a]-Y[b])**2n
 const orient=(i,j,k)=>(X[j]-X[i])*(Y[k]-Y[i])-(Y[j]-Y[i])*(X[k]-X[i])
 for(const [a,b,c,d] of C(S,4)){
   assert(dist(a,d)*orient(d,b,c)-dist(b,d)*orient(d,a,c)+dist(c,d)*orient(d,a,b)!==0n)
 }
 const line=(a,b)=>[Y[a]-Y[b],X[b]-X[a],X[a]*Y[b]-X[b]*Y[a]]
 const H=(a,b)=>'('+line(a,b).map((v,k)=>'('+v+')'+['*x','*y',''][k]).join('+')+')'
 const D=a=>'((x-('+X[a]+'))^2+(y-('+Y[a]+'))^2)'
 const radius=([a,b,c])=>{
  const [u,v,w]=line(a,b)
  const det=u*X[c]+v*Y[c]+w
  assert(det!==0n)
  return [dist(a,b)*dist(a,c)*dist(b,c),det**2n] // four R^2
 }
 const good=W=>C(C(W,3).map(radius),2).every(([[u,v],[r,s]])=>u*s!==r*v)
 assert(C(S,5).every(w=>!good(w)))
 const rows=C(S,4).filter(good)
 const norm=(a,b)=>'('+dist(a,b)+'*'+D(a)+'*'+D(b)+')'
 const old=C(S,3).map(([a,b,c])=>{
  const [u,v,w]=line(b,c),[i,j,k]=line(c,a),[l,m,n]=line(a,b)
  const h=u*X[a]+v*Y[a]+w
  return '('+h+'*(x^2+y^2)-('+[a,b,c].map((p,q)=>(X[p]**2n+Y[p]**2n)+'*'+[H(b,c),H(c,a),H(a,b)][q]).join('+')+'))'
 })
 const ban=[...S.map(D),...C(S,2).map(t=>H(...t)),...old]
 let src='ring R=0,(x,y),dp;\nlist W;\nideal ban='+ban.join(',')+';\n'
 rows.forEach((w,i)=>{
  const e=C(w,2),t=C(w,3).map(radius)
  const polys=[...e.flatMap(([a,b])=>t.map(([u,v])=>v+'*'+norm(a,b)+'-'+u+'*'+H(a,b)+'^2')),...C(e,2).map(([[a,b],[c,d]])=>norm(a,b)+'*'+H(c,d)+'^2-'+norm(c,d)+'*'+H(a,b)+'^2')]
  assert.equal(polys.length,39)
  src+='W['+(i+1)+']=ideal('+polys.join(',')+');\n'
 })
 assert(rows.length>1)
 return src.replaceAll(/\bx\b/g,"(x+17*y)").replace("((x+17*y),y)","(x,y)")
}
const proc=String.raw`
int i,j,k,t,a,b,c,n,q,passes,missing,degmax,slot,best;
ideal F,G,J,L; poly f,g,h,z,r,s1,T;
list A,cache; list rc; int dstep;
for(i=1;i<=size(W);i++){
 L=W[i]; F=0;
 for(j=1;j<=size(L);j++){
  G=factorize(L[j],1);
  for(k=1;k<=size(G);k++){
   g=G[k]; a=1;
   for(t=1;t<=size(ban)&&a;t++){if(g*leadcoef(ban[t])==ban[t]*leadcoef(g)){a=0;}}
   for(t=1;t<=size(F)&&a;t++){if(g*leadcoef(F[t])==F[t]*leadcoef(g)){a=0;}}
   if(a){F[size(F)+1]=g;}
  }
 }
 A[i]=F;
}
F=A[1];
for(a=1;a<=size(F);a++){
 f=F[a]; slot=0;best=1000000;
 for(i=2;i<=size(A);i++){
  G=A[i]; n=0;
  for(j=1;j<=size(G);j++){
   if(f*leadcoef(G[j])==G[j]*leadcoef(f)){n=1000000;break;}
   n=n+deg(G[j]);
  }
  if(n<best){slot=i;best=n;}
 }
 if(!slot){missing++; "shared component"; f; a++;continue;}
 G=A[slot]; cache=list();for(t=1;t<=size(A);t++){cache[t]=0;}
 for(b=1;b<=size(G);b++){
  g=G[b]; T=resultant(f,g,y);
  if(T==0){missing++;"zero resultant";b++;continue;}
  if(deg(T)>degmax){degmax=deg(T);}
  T=T/gcd(T,diff(T,x));
  dstep=0;for(i=2;i<=size(A)&&deg(T)>0;i++){
   if(i==slot){i++;continue;}
   L=A[i]; h=1;
   if(typeof(cache[i])=="int"){rc=list();for(j=1;j<=size(L);j++){rc[j]=resultant(f,L[j],y);};cache[i]=rc;}
   rc=cache[i];
   for(j=1;j<=size(L);j++){
    r=rc[j];
    if(r==0){h=T;break;}
    s1=gcd(T,r);
    if(deg(s1)>0){h=h*s1;}
   }
   if(h!=T){dstep++;} T=gcd(T,h);
  }
  if(deg(T)==0){passes++;b++;continue;}
  J=std(ideal(f,g,T));
  if(dim(J)>0){missing++;b++;continue;}
  if(dim(J)==0){
   h=1;
   for(j=1;j<=size(ban)&&h!=0;j++){h=reduce(h*ban[j],J);}
   z=h;
   for(j=1;j<vdim(J)&&z!=0;j++){z=reduce(z*h,J);}
   if(z!=0){missing++; "unresolved";f;g;J;b++;continue;}
  }
  passes++;
 }
}
"SUMMARY "+string(size(W))+" "+string(size(F))+" "+string(degmax)+" "+string(passes)+" "+string(missing);
quit;
`
for(const [i,P] of tests.concat([tests[0].slice(0,7)]).entries()){
 const out=execFileSync('Singular',['-q'],{input:build(P)+proc,encoding:'utf8',timeout:90000})
 const result=out.match(/SUMMARY (\d+) (\d+) (\d+) (\d+) (\d+)/)
 assert(result&&!out.includes('?'))
 const missing=Number(result[5]);assert(Number(result[4])>0);assert(i===4?missing>0:missing===0)
 console.log(i===4?'positive control, 7 of first 8':'set '+(i+1),result[0])
 assert(!out.includes('?')&&out.includes('SUMMARY'))
}
