// Exact independent checker for general position and every five-point window.
// Points [x,y,w] represent (x/w,y/w); all exact operations use bigint.
import assert from 'node:assert/strict'
import fs from 'node:fs'
const seq=n=>Array.from({length:n},(_,i)=>i)
function choose(a,k){
 if(!k)return [[]]
 return a.flatMap((x,i)=>a.length-i<k?[]:choose(a.slice(i+1),k-1).map(t=>[x,...t]))
}
const abs=x=>x<0n?-x:x
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
const simple=([x,y,w])=>{const g=gcd(gcd(x,y),w)*(w<0n?-1n:1n);return [x/g,y/g,w/g]}
const diff=([x,y,w],[a,b,c])=>[x*c-a*w,y*c-b*w,w*c]
const add=(x,[a,b,c])=>simple(diff(x,[-a,-b,c]))
const sq=([x,y])=>x*x+y*y
const cross=([x,y],[a,b])=>x*b-y*a
const area=(a,b,c)=>cross(diff(b,a),diff(c,a))/a[2]
function rad(a,b,c){
 const h=area(a,b,c)*a[2]*b[2]*c[2]
 const u=sq(diff(a,b))*sq(diff(a,c))*sq(diff(b,c)),v=4n*h*h,g=gcd(u,v)
 return (u/g)+'/'+(v/g)
}
function coc(a,b,c,d){
 const p=diff(a,d),q=diff(b,d),r=diff(c,d)
 return sq(p)*cross(q,r)*q[2]*r[2]+sq(q)*cross(r,p)*r[2]*p[2]+sq(r)*cross(p,q)*p[2]*q[2]===0n
}
function permits(P,z){
 if(!z[2])return false
 for(let i=0;i<P.length;i++){
  if(!sq(diff(P[i],z)))return false
  for(let j=0;j<i;j++){
   if(!area(P[i],P[j],z))return false
   for(let k=0;k<j;k++)if(coc(P[i],P[j],P[k],z))return false
  }
 }
 return true
}
function check(P){
 const s=seq(P.length)
 if(!P.every((p,i)=>permits(P.slice(0,i),p)))return null
 const R=new Map(choose(s,3).map(t=>[t.join(),rad(...t.map(i=>P[i]))]))
 const bad=t=>new Set(choose(t,3).map(k=>R.get(k.join()))).size<10
 const good=choose(s,5).filter(t=>!bad(t))
 return {good,R,bad}
}
// A 37-point check of the distinct-partner step in arXiv:1402.6276v1, p.3.
function sample(){
 const P=[[0n,0n,1n],[2n,0n,1n]]
 for(const [x,y,count] of [[1,1,1],[1,-1,1],[-1,1,2],[-1,-1,2],[7/5,1/5,2]]){
  let m=0
  for(let t=2;m<count;t++){
   assert(t<200)
   const a=BigInt(Math.round(5*x)),b=BigInt(Math.round(5*y)),k=BigInt(t)
   const z=simple([2n*(a+k*b),2n*k*(a+k*b),5n*(1n+k*k)])
   if(permits(P,z)){P.push(z);m++}
  }
 }
 for(let i=1n;P.length<37;i++){
  const p=[i,i*i,1n]
  if(permits(P,p))P.push(p)
 }
 const r=check(P)
 assert(r)
 const partners=[[1,3],[4,5],[6,7],[8,9]]
 for(const [i,j] of [[1,2],...partners])assert.equal(r.R.get([0,i,j].join()),'2/1')
 const windows=[...seq(33).map(t=>[0,1,2,3,4+t]),...partners.slice(1).map(t=>[0,1,2,...t])]
 assert.equal(new Set(windows.map(t=>t.join())).size,36)
 assert(windows.every(r.bad))
 console.log('37 point control first ten',P.slice(0,10).map(a=>a.join(',')).join(' | '))
 console.log('37 point control GP, verified 36 windows with 4 designated partners, total good',r.good.length,'of',choose(seq(37),5).length)
}
if(process.argv[2]==='control')sample()
// Generate points as intersections of two radius circles sharing an old point.
// No coordinates rounded in the modular screen. Only exact Q survivors propagate.
// The screen is a search heuristic, NOT a proof of nonexistence.
function isqrt(n){
 if(n<0n)return null
 if(!n)return 0n
 let a=1n<<BigInt(Math.ceil(n.toString(2).length/2))
 for(;;){const b=(a+n/a)/2n;if(b>=a)return a*a===n?a:null;a=b}
}
const p=1000003
const rem=a=>Number((a%1000003n+1000003n)%1000003n)
const inv=new Int32Array(p),rt=new Int32Array(p).fill(-1)
inv[1]=1
for(let i=2;i<p;i++)inv[i]=p-(Math.floor(p/i)*inv[p%i])%p
for(let i=0;i<=p/2;i++)rt[i*i%p]=i
const red=([x,y,z])=>[rem(x)*inv[rem(z)]%p,rem(y)*inv[rem(z)]%p]
function restore(P,i,[j,f,L]){
 const [x,y,w]=diff(P[j],P[i]),[u,v]=f.split('/').map(BigInt)
 const b=v*(x*x+y*y),a=4n*u*w*w-b
 let k=isqrt(a*b)
 if(k===null)return null
 if(rem(k)*inv[rem(b)]%p!==L)k=-k
 return simple([x*b-y*k,y*b+x*k,w*b])
}
function next(P,deep=false){
 const n=P.length,S=seq(n),Z=P.map(red),xx=Z.map(t=>t[0]),yy=Z.map(t=>t[1])
 if(P.some(q=>!rem(q[2])))return []
 const old=check(P)
 assert(old&&old.good.length===0)
 const R=Array.from({length:n},()=>Array.from({length:n},()=>Array(n)))
 const pairs=choose(S,2),radm=new Map()
 for(const [seqno,rr] of old.R){
  const [a,b,c]=seqno.split(',').map(Number)
  const [u,v]=rr.split('/').map(BigInt)
  const k=rem(u)*inv[rem(v)]%p
  if(!k)return []
  R[a][b][c]=R[a][c][b]=R[b][a][c]=R[b][c][a]=R[c][a][b]=R[c][b][a]=k
  radm.set(k,rr)
 }
 const W=[]
 for(const [a,b,c,d] of choose(S,4)){
  const t=[R[a][b][c],R[a][b][d],R[a][c][d],R[b][c][d]]
  if(new Set(t).size===4)W.push([a,b,c,d,...t])
 }
 // Every extension must hit one of these four-point tests, including
 // equalities between new triangles on adjacent or disjoint edges.
 const cache=new Float64Array(n*n),tag=new Int32Array(n*n)
 let cnt=0
 function hits(X,Y){
  cnt++
  for(const w of W){
   let hit=false
   const values=w.slice(4)
   for(let a=0;a<3&&!hit;a++)for(let b=a+1;b<4;b++){
    const i=w[a],j=w[b],k=i*n+j
    if(tag[k]!==cnt){
     const x=xx[i]-X,y=yy[i]-Y,u=xx[j]-X,v=yy[j]-Y
     const h=(x*v-u*y+p*p*2)%p
     if(!h)return false
     const d=((x-u)**2+(y-v)**2)%p
     cache[k]=(x*x+y*y)%p*((u*u+v*v)%p)%p*d%p*inv[4*h*h%p]%p
     tag[k]=cnt
    }
    if(values.includes(cache[k])){hit=true;break}
    values.push(cache[k])
   }
   if(!hit)return false
  }
  return true
 }
 const seen=new Set(Z.map(([x,y])=>x*p+y)),out=[]
 for(const i of S){
  const rows=[],known=new Set()
  for(const j of S)if(j!==i){
   const dx=xx[j]-xx[i],dy=yy[j]-yy[i],l=(dx*dx+dy*dy)%p
   const factors=deep?radm.keys():new Set(S.filter(k=>k!==j&&k!==i).map(k=>R[i][j][k]))
   for(const r of factors){
    const z=rt[(4*r*inv[l]+p-1)%p]
    if(z<0)continue
    for(const t of [z,(p-z)%p]){
     const u=(dx-dy*t+2*p*p)%p,v=(dy+dx*t+2*p*p)%p
     const key=u*p+v
     if(known.has(key))continue
     known.add(key)
     const row=[j,radm.get(r),t]
     for(const [s,t0,other] of rows){
      const x=v-t0,y=s-u,den=(x*x+y*y)%p
      if(!den)continue
      const h=(u*x+v*y+2*p*p)%p*inv[den]%p
      const X=(xx[i]+x*h+p*p)%p,Y=(yy[i]+y*h+p*p)%p
      if(seen.has(X*p+Y))continue
      seen.add(X*p+Y)
      if(!hits(X,Y))continue
      const D=restore(P,i,row),E=restore(P,i,other)
      if(!D||!E)continue
      const [m,g]=diff(D,E),u0=-g,v0=m
      const a=D[0]*u0+D[1]*v0,b=D[2]*(u0*u0+v0*v0)
      if(!b)continue
      const pt=add(P[i],[a*u0,a*v0,b])
      if(!permits(P,pt))continue
      const trial=P.concat([pt])
      if(!check(trial).good.length)out.push(trial)
     }
     rows.push([u,v,row])
    }
   }
  }
 }
 return out
}
function run(){
 let state=827
 const random=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)/2**32)
 const score=P=>P.flat().reduce((a,x)=>Math.max(a,abs(x).toString().length),0)
 const limit=Number(process.argv[3]||30)
 let pool=[]
 for(const i of seq(limit)){
  const S=[[0n,0n,1n],[1n,0n,1n]]
  while(S.length<4){
   let a=BigInt(Math.floor(9*random())-4),b=BigInt(Math.floor(9*random())-4)
   if(i%2===0&&S.length===3){a=1n-S[2][0];b=-S[2][1]}
   const t=[a,b,1n];if(permits(S,t))S.push(t)
  }
  pool.push(S)
 }
 for(let n=4;n<13;n++){
  const candidates=new Map()
  for(const S of pool)for(const T of next(S,n>=5&&n<=9)){
   // Remove equivalent copies up to metric spectrum and scale.
   const sig=choose(T,2).map(([a,b])=>{const d=diff(a,b);return rem(sq(d))*inv[rem(d[2]**2n)]%p}).sort((a,b)=>a-b).join(',')
   candidates.set(sig,T)
  }
  console.log('n',n+1,'tested parents',pool.length,'verified unique spectra',candidates.size)
  if(!candidates.size)break
  pool=[...candidates.values()].map(t=>[score(t)+random()*6,t]).sort((a,b)=>a[0]-b[0]).slice(0,limit).map(q=>q[1])
  if(n>=7)for(const P of pool)console.log('exact witness',P.map(t=>t.join(',')).join(' | '))
 }
}
if(process.argv[2]==='search')run()
