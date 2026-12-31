// Finite pieces of the eight direct lists proof, plus a rational interval control.
// No floating point geometry or optimization over sample coordinates.
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
function choose(a,k){
 if(!k)return [[]]
 return a.flatMap((x,i)=>i+k>a.length?[]:choose(a.slice(i+1),k-1).map(t=>[x,...t]))
}
const edges=choose(seq(5),2)
const separate=(a,b)=>a.every(x=>!b.includes(x))
const key=e=>e.join('')
const factors=[]
function factor(E,parts){
 if(!E.length){factors.push(parts);return}
 for(const b of E.slice(1))if(separate(E[0],b))factor(E.filter(e=>e!==E[0]&&e!==b),[...parts,[E[0],b]])
}
factor(edges,[])
const fixed=factors.filter(p=>key(p[0][1])==='23')
assert.equal(factors.length,6)
assert.equal(fixed.length,2)
console.log('K5 decompositions, fixed first matching:',factors.length,fixed.length)
for(const f of fixed)console.log(f.map(g=>g.map(key).join('=')).join(' '))
let E=edges
for(const expected of [['01','04','34'],['02','04','24']]){
 const eligible=E.filter(e=>e.every(i=>{
   const js=E.filter(b=>b.includes(i)).flat().filter(j=>i!==j)
   return e.includes(Math.min(...js))||e.includes(Math.max(...js))
 }))
 assert.deepEqual(eligible.map(key),expected)
 const pairs=choose(eligible,2).filter(([a,b])=>separate(a,b))
 console.log('extreme edges, possible repeated maxima:',eligible.map(key),pairs.length)
 if(pairs.length)E=E.filter(e=>!pairs[0].includes(e))
}
// All triples of set partitions on five labels into pairwise disjoint edge sets.
const graphs=new Set()
function parts(a){
 if(a.length===5){graphs.add(edges.reduce((v,[i,j],k)=>v+(a[i]===a[j]?2**k:0),0));return}
 for(let j=0;j<=1+Math.max(-1,...a);j++)parts([...a,j])
}
parts([])
const size=n=>n?1+size(n&(n-1)):0
let max=0,checked=0
for(const a of graphs)for(const b of graphs)for(const c of graphs){
 if((a&b)||(b&c)||(a&c))continue
 checked++
 if(Math.max(a,b,c)!==1023)max=Math.max(max,size(a|b|c))
}
assert.equal(graphs.size,52);assert.equal(max,8)
console.log('partitions, disjoint triples, non-full maximum:',graphs.size,checked,max)
const quadruples=choose(seq(5),4)
const gaps=quadruples.map(([a,b,c,d])=>seq(4).map(i=>Number(i>=a&&i<b)-Number(i>=c&&i<d)))
let reps=0
for(let i=0;i<32;i++){
 const s=gaps.filter((_,j)=>i>>j&1)
 if(choose(s,2).some(([a,b])=>a.every((x,j)=>x>=b[j])||a.every((x,j)=>x<=b[j])))continue
 reps=Math.max(reps,s.length)
}
assert.equal(reps,3)
const t=4+reps
assert.equal(Math.floor(t*2/5),2)
console.log('duplicate pair sums, hit triples, least-hit upper:',reps,t,Math.floor(t*2/5))
const counts=seq(6).map(i=>choose(seq(8),i).length*choose(seq(5),5-i).length)
assert.deepEqual(counts,[1,40,280,560,350,56])
assert.equal(counts.reduce((a,b)=>a+b),1287)
assert.equal(counts.slice(2).reduce((a,b)=>a+b),1246)
console.log('five-subset counts by outside labels:',counts)
// Fixed point scale. For squared parameters p/S,q/S,r/S,
// F=(1+uv)(1+uw)(1+vw)/(uvw) is num/den.
const S=10n**26n,x=S/16n,y=S/2n,z=4n*S
const num=(p,q,r)=>(S*S+p*q)*(S*S+p*r)*(S*S+q*r)
const den=(p,q,r)=>S**3n*p*q*r
const test=(...v)=>16n*num(...v)-495n*den(...v)
assert.equal(test(x,y,z),0n)
function root(b,base,lo,hi,rising){
 const g=t=>test(base,b,t)*(rising?1n:-1n)
 assert(g(lo)<0n&&g(hi)>0n)
 while(hi-lo>1n){let m=(lo+hi)/2n;if(g(m)>0n)hi=m;else lo=m}
 return [lo,hi]
}
function limits(b){
 const d=root(b,y,18n*S/10n,2n*S,false)
 const f=root(b,z,10n*S,11n*S,true)
 // F(x,d,f) increases in d and f here since x*d^2*f and x*f^2*d exceed one.
 assert(x*d[0]*d[0]*f[0]>S**4n&&f[0]>d[1])
 return {d,f,lo:test(x,d[0],f[0]),hi:test(x,d[1],f[1])}
}
let lo=5n*S/64n,hi=2n*S/25n
assert(limits(lo).hi<0n&&limits(hi).lo>0n)
for(let i=0;i<52;i++){
 const m=(lo+hi)/2n,b=limits(m)
 if(b.lo>0n)hi=m
 else {assert(b.hi<0n);lo=m}
}
assert(limits(lo).hi<0n&&limits(hi).lo>0n)
// Uniform brackets on both implicit roots. F(base,b,t) decreases in b,
// since base*t*b^2<1; the sign for t is that of base*b*t^2-1.
const d=[limits(hi).d[0],limits(lo).d[1]],f=[limits(lo).f[0],limits(hi).f[1]]
for(const [base,[l,h],rising] of [[y,d,false],[z,f,true]]){
 assert(base*h*hi*hi<S**4n)
 const sign=rising?1n:-1n
 assert(sign*(base*lo*l*l-S**4n)>0n&&sign*(base*hi*h*h-S**4n)>0n)
 for(const b of [lo,hi])assert(sign*test(base,b,l)<=0n&&sign*test(base,b,h)>=0n)
}
const box=[[x,x],[lo,hi],[y,y],d,[z,z],f]
assert(box.slice(1).every(([l],j)=>box[j][1]<l))
const mag=i=>i>>1
for(const I of choose(seq(12),4)){
 const prod=k=>I.reduce((p,i)=>p*box[mag(i)][k],1n)
 assert(prod(0)>S**4n||prod(1)<S**4n)
}
const special=new Set(['024','035','123','145'])
let ranges=new Map()
function color(T){
 const labels=T.map(mag).sort(),id=key(labels)
 const L=labels.map(i=>box[i][0]),H=labels.map(i=>box[i][1])
 const lower=num(...L)*S/den(...H),upper=num(...H)*S/den(...L)+1n
 if(special.has(id)){assert(16n*lower<=495n*S&&495n*S<=16n*upper);return 'K'}
 assert(16n*lower>495n*S||16n*upper<495n*S)
 ranges.set(id,[lower,upper]);return id
}
const colors=new Map(choose(seq(12),3).map(T=>[T.join(','),color(T)]))
for(const [[a,b],[c,d0]] of choose([...ranges.values()],2))assert(b<c||d0<a)
const col=T=>colors.get(T.slice().sort((a,b)=>a-b).join(','))
const bad=I=>{
 const values=choose(I,3).map(col)
 return new Set(values).size<values.length
}
const twelve=seq(12),windows=choose(twelve,5)
assert(windows.every(bad))
const Z=windows.filter(I=>!choose(I,4).some(bad))
assert.equal(Z.length,192)
console.log('12-point IVT bracket for b:',String(lo),String(hi),'scale',String(S))
console.log('different radii, bad five-sets, unmarked five-sets:',ranges.size+1,windows.length,Z.length)
const hist={}
for(const B of Z){
 const outside=twelve.filter(i=>!B.includes(i))
 const m=choose(outside,3).map(U=>choose(B,2).filter(([a,b])=>new Set(U.map(i=>col([a,b,i]))).size<3).length)
 const full=choose(outside,2).filter(([i,j])=>choose(B,2).every(([a,b])=>col([a,b,i])===col([a,b,j])))
 assert.equal(full.length,1)
 assert(m.every(k=>k===0||k===10))
 assert.equal(m.filter(k=>k===10).length,5)
 const n=B.filter(i=>outside.includes(i^1)).length
 assert.equal(n,5)
 // With no marked four-set on B+x, the common radius K comes from
 // four old modulus triples on six labels. For x two distinct chords
 // are available from the two K triples containing x.
 for(const x0 of outside){
   const D=B.concat(x0)
   if(choose(D,4).some(bad))continue
   const T=choose(D,3).filter(t=>t.includes(x0)&&col(t)==='K')
   assert.equal(T.length,2)
   assert.equal(new Set(T.flat()).size,5)
   for(const t of T)assert(choose(D,3).some(w=>!w.includes(x0)&&col(w)==='K'&&new Set(t.concat(w)).size===5))
 }
 const label=m.filter(k=>k===10).length
 hist[label]=(hist[label]??0)+1
}
console.log('12-point control: triples fully covered by old edges -> anchor sets',hist)

// Check Hall obstructions for the two sides of a maximum color class.
// A neighborhood smaller than a set of size h would omit n-h+1 or more
// vertices on the other side. Every missing rectangle has both sides <=2.
for(const k of [4,5,6]){
 const a=Math.min(k,10-k), b=10-a
 for(let h=1;h<=a;h++)assert(h>2||b-h+1>2)
}
// Local adjacency to four unmatched vertices in a maximum matching.
let patterns=0
for(let l=1;l<16;l++)for(let r=1;r<16;r++){
 if(seq(4).some(i=>l>>i&1 && (r&~(1<<i))))continue
 assert(l===r&&size(l)===1)
 patterns++
}
assert.equal(patterns,4)
const pairs=seq(6).map(i=>[2*i,2*i+1])
const exceptional=choose(seq(13),3).filter(t=>pairs.some(e=>e.every(x=>t.includes(x))))
assert.equal(exceptional.length,66)
console.log('unaugmentable neighbor patterns, triples guaranteed',patterns,286-exceptional.length)
