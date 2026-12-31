// Independent integer checks for the common-pole bounds. No geometry package.
import assert from 'node:assert/strict'
function C(n,k){let a=1; for(let i=1;i<=k;i++)a=a*(n+1-i)/i;return a}
function partitions(n,k=4){
 if(!n)return [[]]
 let result=[]
 for(let a=Math.min(k,n);a>=1;a--)
  for(const tail of partitions(n-a,a))result.push([a,...tail])
 return result
}
for(const n of [11,12,13]){
 const b=Math.floor((n-2)/2), d=Math.floor((n-1)/4)
 const p=Math.floor(C(n-1,2)/2)
 const single=n*p+(n-6)*Math.floor(n/2)*b
 const throughOld=C(n-1,4)+(n-1)*Math.floor(C(n-2,2)/2)
 const block=k=>C(k,2)*b*(n-4)+k*(4-k)*d-(k===4?5*(n-4):0)
 const dp=[0]
 for(let m=1;m<=n;m++)dp[m]=Math.max(...[1,2,3,4].filter(k=>k<=m).map(k=>block(k)+dp[m-k]))
 console.log('n',n,'one pencil, external or old',single,throughOld,'blocks',[1,2,3,4].map(block))
 const upper=[0,1,2].map(c=>{
  const parts=partitions(n-c)
  const score=xs=>xs.reduce((a,k)=>a+block(k),0)
  const best=Math.max(...parts.map(score))
  assert.equal(best,dp[n-c])
  const total=best+c*p+(c===2?(n-6)*b:0)
  console.log('  on baseline',c,'partitions',parts.length,'max at',parts.find(xs=>score(xs)===best).join('+'),'upper',total)
  return total
 })
 const U=Math.max(...upper)
 assert.equal(U,({11:356,12:600,13:708})[n])
 assert.equal(single,({11:342,12:504,13:639})[n])
 assert.equal(throughOld,({11:390,12:572,13:819})[n])
 const windows=n===13?[C(n,5),C(n,5)-C(n-2,5),C(n,5)-1-(n-5)*5]:[C(n,5)]
 for(const t of windows){
  assert(t>Math.max(single,throughOld,U))
  console.log('  windows',t,'outside any pencil >=',t-Math.max(single,throughOld),'outside any triple >=',t-U,'sign changes for second pole >=',t-single)
 }
}
// Direct test of the orthocentric block and the signed inversion law.
// Distances are squared. All calculations use exact BigInt numerator/denominator pairs.
const sum=([a,b],[c,d])=>[a*d+c*b,b*d]
const mul=([a,b],[c,d])=>[a*c,b*d]
const sub=(a,[c,d])=>sum(a,[-c,d])
const sq=x=>mul(x,x)
const div=(a,[c,d])=>{assert(c!==0n);return mul(a,[d,c])}
const eq=([a,b],[c,d])=>a*d===c*b
const vec=(x,y)=>[[BigInt(x),1n],[BigInt(y),1n]]
const minus=(a,b)=>a.map((x,j)=>sub(x,b[j]))
const dot=(a,b)=>sum(mul(a[0],b[0]),mul(a[1],b[1]))
const det=(a,b)=>sub(mul(a[0],b[1]),mul(a[1],b[0]))
const norm=a=>dot(a,a)
const inv=(a,q)=>{const z=minus(a,q);return z.map(x=>div(x,norm(z)))}
function circle([a,b,c]){
 const u=minus(b,a),v=minus(c,a),D=mul([2n,1n],det(u,v))
 const w=[div(sub(mul(norm(u),v[1]),mul(norm(v),u[1])),D),
          div(sub(mul(norm(v),u[0]),mul(norm(u),v[0])),D)]
 return [a.map((x,j)=>sum(x,w[j])),norm(w)]
}
const pts=[vec(2,3),vec(2,3).map(x=>div(x,[11n,1n])),vec(9,-6).map(x=>div(x,[11n,1n])),[[-1n,1n],[2n,3n]]]
for(const [a,b,c,d] of [[0,1,2,3],[0,2,1,3],[0,3,1,2]])assert.equal(dot(minus(pts[a],pts[b]),minus(pts[c],pts[d]))[0],0n)
for(const q of [vec(0,0),vec(1,0),vec(4,-2)]){
 let radii=[],old=[]
 for(let i=0;i<4;i++){
  const T=pts.filter((_,j)=>j!==i)
  const [o,r]=circle(T), power=sub(norm(minus(o,q)),r)
  const [oi,ri]=circle(T.map(a=>inv(a,q)))
  assert(eq(ri,div(r,sq(power))))
  assert(oi.every((x,j)=>eq(x,div(minus(o,q)[j],power))))
  old.push(r); radii.push(ri)
 }
 assert(old.every(x=>eq(x,old[0])))
 assert.equal(radii.every(x=>eq(x,radii[0])),q[0][0]!==4n)
}
console.log('orthocentric four: original and two poles pass, control pole fails; inversion identities checked')
// k disjoint bases in rank three, using the worst allowed support weight.
for(const [n,total,expected] of [[11,462,11],[13,825,21],[13,1246,46],[13,1287,47]]){
 const pivot=Math.floor(C(n-1,2)/2),b=Math.floor((n-2)/2)
 const line=2*pivot+(n-6)*b
 const outside=n*pivot+(n-6)*Math.floor(n/2)*b
 let atLabel=C(n-1,4)+(n-1)*Math.floor(C(n-2,2)/2)
 if(total===825){
  const removedOneOfPair=C(12,4)+Math.floor(C(11,2)/2)+11*10
  const removedOther=C(12,4)-C(10,4)+12*Math.floor(C(11,2)/2)
  assert.deepEqual([removedOneOfPair,removedOther],[632,609])
  atLabel=Math.max(removedOneOfPair,removedOther)
 }
 const bounds=[0,line,Math.max(outside,atLabel)].map((cap,r)=>Math.ceil((total-cap)/(n-4)))
 const k=Math.min(...bounds.map((v,r)=>Math.floor(v/(3-r))))
 assert.equal(k,expected)
 console.log('windows',total,'records outside ranks 0,1,2 >=',bounds,'disjoint bases >=',k)
}
// A separate control for three independent rows, not a putative all-bad set.
// The three chords have axes y=23, x=61 and y=91. A pivot at (10,20)
// produces two positive sign pairs and one opposite sign pair.
function probeWitness(axis,t){
 const [x,y,dx,dy]=axis
 const a=vec(x-dx,y-dy), b=vec(x+dx,y+dy)
 const offset=dx===0?[4,0]:[0,3]
 const extra=(s,k)=>[[BigInt((x+s*offset[0])*(k*k+1)+5*(1-k*k)),BigInt(k*k+1)],
                     [BigInt((y+s*offset[1])*(k*k+1)+10*k),BigInt(k*k+1)]]
 return [a,b,extra(-1,t),extra(1,t+2)]
}
const blocks=[probeWitness([10,23,4,0],5),probeWitness([61,44,0,3],11),probeWitness([-70,91,4,0],19)]
const q=vec(10,20),data=blocks.flat()
let triples=0,quads=0
for(let i=0;i<data.length;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){
 const T=[data[i],data[j],data[k]]
 const [O,r]=circle(T) // asserts nonzero determinant
 assert(!eq(norm(minus(O,q)),r))
 triples++
 for(let l=0;l<k;l++){
  assert(!eq(norm(minus(O,data[l])),r))
  quads++
 }
}
const neg=([x,y])=>[-x,y]
const area=([a,b,c])=>det(minus(b,a),minus(c,a))
const rows=blocks.map(([a,b,c,d])=>{
 const terms=[c,d].map(w=>{
  const T=[a,b,w], [o,r]=circle(T), s=sub(norm(minus(o,q)),r)
  assert(eq(r,[25n,1n]))
  const U=T.map(x=>inv(x,q)),[e,r2]=circle(U)
  assert(eq(neg(mul(area(U),T.map(x=>norm(minus(x,q))).reduce(mul))),mul(area(T),s)))
  return [[1n,1n],...e.map(x=>mul([-2n,1n],x)),sub(norm(e),r2)].map(x=>mul(s,x))
 })
 return terms[0].map((x,i)=>sub(x,terms[1][i]))
})
const det3=([a,b,c])=>[0,1,2].map(i=>mul(a[i],det([b[(i+1)%3],b[(i+2)%3]],[c[(i+1)%3],c[(i+2)%3]]))).reduce(sum)
const cof=[0,1,2,3].map(j=>det3(rows.map(r=>r.filter((_,i)=>j!==i))))
assert.deepEqual(cof.map(([x])=>x===0n),[true,true,true,false])
assert.deepEqual(rows.map(r=>r[0][0]!==0n),[true,true,true])
console.log('independent triple control:',triples,'nondegenerate triples,',quads,'noncyclic quadruples; recovered pole (0,0)')
