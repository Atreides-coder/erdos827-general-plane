import assert from 'node:assert/strict'
const p=1000003,mod=x=>{assert(Number.isSafeInteger(x));return ((x%p)+p)%p}
for(let i=2;i*i<=p;i++)assert(p%i)
function power(a,n){let b=1;for(;n;n>>=1,a=mod(a*a))if(n&1)b=mod(b*a);return b}
const inv=x=>{assert(mod(x));return power(mod(x),p-2)}
const div=(x,y)=>mod(mod(x)*inv(y)),half=x=>div(x,2)
const det=(x,y)=>mod(x[0]*y[1]-x[1]*y[0]),mul=(x,y)=>x.map((a,i)=>mod(a*y[i]))
const add=(x,y)=>x.map((a,i)=>mod(a+y[i])),sc=(x,a)=>x.map(v=>mod(v*a)),sub=(x,y)=>add(x,sc(y,-1))
const sq=x=>mul(x,x),N=x=>mod(x[0]*x[1]),pt=a=>[mod(a+inv(a)),mod(a-inv(a))]
function mark(x,y,a,b){return det(mul(sub(a,x),sub(a,y)),mul(sub(b,x),sub(b,y)))}
function solve(x,y,b,c){return [div(b*y[1]-c*x[1],det(x,y)),div(c*x[0]-b*y[0],det(x,y))]}
function circle(a,b,c){
  const v=sub(b,a),w=sub(c,a),q=solve(v,w,2*N(v),2*N(w))
  return add(sc(a,2),q.reverse()) // twice center
}
function nine(a,b,c){return circle(add(a,b),add(b,c),add(c,a))}
function hyp(a,b,c){ // centered at c, equal to constant on a,b
 const u=sq(sub(a,c)),v=sq(sub(b,c)),d=sub(u,v)
 assert(det(u,v))
 return [[d[1],-d[0]],det(u,d)]
}
function collide(x,y,z,w){return mark(x,y,z,w)||0}
function any(s){for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(!collide(s[i],s[j],...s.filter((_,k)=>k!=i&&k!=j)))return true;return false}
function double(a,b,c){
 const A=[a,-a,b,-b,c,-c].map(pt)
 const g=nine(A[0],A[1],A[2]),h=nine(A[4],A[5],A[3]),r=sub(g,h)
 let d=[r[0],-r[1]],t=div(N(add(g,d))-N(g)-N(d),N(d))
 let C=sc(d,div(t,4))
 assert(t&&N(sub(sc(C,4),g))==N(g)&&N(sub(sc(C,4),h))==N(h))
 let [u,v]=hyp(A[0],A[1],C),[j,k]=hyp(A[4],A[5],C)
 let D=solve(u,j,v,k)
 let z=D.map(x=>power(x,(p+1)/4));if(z.some((x,i)=>mod(x*x)!=D[i]||!x))return false
 let n=0
 for(let i of [-1,1])for(let l of [-1,1]){
   const X=add(C,mul(z,[i,l])),Y=sub(sc(C,2),X)
   for(let t of [[0,1,2],[4,5,3]])for(let j of t)for(let k of t)assert(!mark(X,Y,A[j],A[k]))
   for(let j=0;j<6;j++)for(let k=0;k<j;k++)for(let r=0;r<k;r++){n++;assert(!any([A[j],A[k],A[r],X]))}
 }
 console.log("two central triples",a,b,c,"squares",D,"triangle tests",n)
 return true
}
let ok=false
for(let c=17;!ok&&c<70;c++)ok=double(8,11,c)
assert(ok)
const P=[8,-8,11,-11,17].map(pt)
let tran=0,op=0,overlap=0
for(let i=0;i<5;i++)for(let j=0;j<i;j++){
 const x=P[i],y=P[j],T=P.filter((_,k)=>k!=i&&k!=j),s=add(x,y)
 const id=T.map(v=>P.indexOf(v))
 // Case I: T contains one endpoint from each pair of A.
 if((i^1)==j){
    assert(!s.some(Boolean))
    overlap++
 }else{
 let [a,b,c]=T
 const g=nine(a,b,c)
 // |2S-g|=R, |4S-2s-g|=R. Eliminate squares.
 const R=N(sub(sc(add(a,b),2),g))
 const u=sub(g,sc(s,2)),d=[u[0],-u[1]]
 // let m=2S-g; N(m)=R, N(2m+u)=R gives 2*(m_z u_w+m_w u_z)=-3R-N(u)
 assert(N(u))
 const w=sc(u,div(-3*R-N(u),4*N(u)))
 const k=div(R-N(w),N(d))
 const evalAt=t=>{
   let twiceS=add(add(g,w),sc(d,t))
   let A=T.map(v=>sub(sc(twiceS,half(1)),v))
   return [mark(x,y,A[0],A[1]),mark(x,y,A[0],A[2])]
 }
 // evaluate at 0,1,-1; both determinants have degree <= 3, not necessarily quadratic
 function reduce(t){
   const a=evalAt(t),b=evalAt(-t)
   return [sc(add(a,b),half(1)),sc(sub(a,b),inv(2*t))]
 }
 const e=evalAt(0),[r,l]=reduce(1),[,m]=reduce(2)
 let f=add(e,sc(sub(r,e),k)),v=add(l,sc(sub(m,l),div(k-1,3)))
 if(i<4){assert(id.includes(i^1)&&id.includes(j^1)&&v.some(Boolean));overlap++}
 else{assert(det(f,v)||f.some((a,b)=>mod(a*a-k*mod(v[b]*v[b]))!=0))
 tran++}
 }
 // Case II: any two members of T are an antipodal pair of A
 for(let t=0;t<3;t++){
   let a=T[(t+1)%3],b=T[(t+2)%3],c=T[t],C=sc(add(a,b),half(1)),v=sub(add(a,b),c)
   if((id[(t+1)%3]^1)==id[(t+2)%3]){
       overlap++;continue
   }
   // m=C+q, m'=C-q. The odd part of M(X,Y;v,m) is linear.
   const F=z=>mark(x,y,v,add(C,z)),G=z=>mark(a,b,c,add(C,z))
   let l=[mod(F([1,0])-F([-1,0])),mod(F([0,1])-F([0,-1]))]
   let d=[l[1],-l[0]],o=[0,0],lin=mod(F(d)-F(sc(d,-1)))
   assert(!lin)
   assert(l.some(Boolean)&&det([F(o),G(o)],[F(d),G(d)]))
   op++
 }
}
console.log("all-marked opposite another triangle",tran,op,"structural exclusions",overlap)
assert(tran+op+overlap==40)
// Exhaustive graph-only check; triangles are subsets of the 6 labels.
let split={},graphs=0
for(let g=0;g<32768;g++){
 const e=(a,b)=>(g>>(a*(a-1)/2+b))&1
 let ts=[],holes=[]
 for(let a=0;a<6;a++)for(let b=0;b<a;b++)for(let c=0;c<b;c++){
   let v=e(a,b)+e(a,c)+e(b,c),s=2**a+2**b+2**c
   if(!v)holes.push(s)
   if(v==3)ts.push(s)
 }
 if(holes.length>2)continue
 graphs++
 if(!ts.length){
   assert(holes.length==2)
   let n=(holes[0]&holes[1]).toString(2).split('1').length-1
   assert(n==0||n==2)
   split[n]=(split[n]||0)+1
 }
}
console.log('graphs with at most two independent triples',graphs,'triangle-free by intersection',split)
// Independent verification of the two edge choices in section 6.
// Fix the unique triangle at 012 by relabeling. Among edges in 345,
// even if one of them only has the XY witness, the pair still exists.
let single=0,choices=0
for(let g=0;g<32768;g++){
 const edge=(a,b)=>(g>>(Math.max(a,b)*(Math.max(a,b)-1)/2+Math.min(a,b)))&1
 if(!edge(0,1)||!edge(0,2)||!edge(1,2))continue
 let many=0,H=[]
 for(let a=0;a<6;a++)for(let b=0;b<a;b++)for(let c=0;c<b;c++){
   let n=edge(a,b)+edge(a,c)+edge(b,c)
   if(n==3)many++
   if(n==0)H.push([a,b,c])
 }
 if(many!=1||H.length>2)continue
 single++
 const holes=H.filter(([a,b,c])=>b>=3&&c<3)
 assert(holes.length)
 for(let [m,n,e] of holes){
   let [u,v]=[0,1,2].filter(x=>x!=e),l=12-m-n
   let cross=edge(u,m)||edge(u,n)||edge(v,m)||edge(v,n)
   let two=edge(u,m)&&edge(v,n)||edge(u,n)&&edge(v,m)
   assert(two||cross&&(edge(l,m)+edge(l,n)==2))
   choices++
 }
}
console.log('unique triangle 012',single,'independent triples checked',choices)
