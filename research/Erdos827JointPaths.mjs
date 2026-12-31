// Every graph of maximum degree 2 in which every degree-2 vertex has
// a leaf neighbor is a union of paths on 2, 3 and 4 vertices.
// Enumerate component counts, possible low-cost edges and their hidden partners.
// No coordinate sampling, no restriction on the other (unselected) equalities.
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
const disjoint=(a,b)=>!a.some(x=>b.includes(x))
for(const n of [8,9]){
 const groups=new Map()
 let checked=0
 for(let a=0;2*a<n;a++)for(let b=0;2*a+3*b<n;b++)for(let c=0;2*a+3*b+4*c<n;c++){
  const E=[],shape='2'.repeat(a)+'3'.repeat(b)+'4'.repeat(c)
  let i=0
  for(const k of shape){for(let j=1;j<+k;j++)E.push([i+j-1,i+j]);i+=+k}
  const ids=seq(E.length)
  if(ids.length<2)continue
  const adj=E.map((e,i)=>ids.filter(j=>i!==j&&!disjoint(e,E[j])))
  // H = items whose registered mark has a right angle at the private base endpoint.
  for(let mask=0;mask<1<<ids.length;mask++){
   const H=ids.filter(j=>(mask>>j)&1)
   if(H.length>3||H.some(j=>adj[j].length>1))continue
   const attached=H.flatMap(j=>adj[j])
   if(!disjoint(attached,H)||new Set(attached).size!==attached.length)continue
   const isolated=H.filter(j=>adj[j].length===0)
   const possible=[]
   for(const j of ids)for(const k of ids)if(j<k&&disjoint(E[j],E[k])){
    const U=[...E[j],...E[k]]
    if(!ids.some(h=>h!==j&&h!==k&&E[h].every(x=>U.includes(x))))possible.push([j,k])
   }
   const cost=n===8?6*H.length+27*attached.length+18*(ids.length-H.length-attached.length):
    12*H.length+51*attached.length+34*(ids.length-H.length-attached.length)
   function check(ds){
    const t=ds.length
    if(t<isolated.length){
     const j=isolated[t]
     for(const d of seq(n-1)){
      if(E[j].includes(d)||ds.includes(d))continue
      if(ds.some((e,k)=>E[j].includes(e)&&E[isolated[k]].includes(d)))continue
      check([...ds,d])
     }
     return
    }
    const ok=possible.filter(([j,k])=>!isolated.some((h,r)=>h===j?E[k].includes(ds[r]):h===k&&E[j].includes(ds[r])))
    if(new Set(ok.flat()).size!==ids.length)return
    checked++
    const gap=cost-(n===8?12:18)*ok.length
    if(gap<0)console.log({shape,H,attached,ds,ok,gap})
    assert(gap>=0)
    groups.set(shape,Math.min(gap,groups.get(shape)??1e6))
   }
   check([])
  }
 }
 const slot=n===8?27:51,unit=n===8?12:18,fee=n===8?6:12
 const cap=n*Math.floor((n-1)/2)
 assert.equal(2*slot,(n-4)*unit+fee)
 console.log('n',n,'relaxed plans',checked,'min surplus by path sizes, units 1/'+unit,Object.fromEntries(groups))
 console.log('slots',cap,'upper',slot*cap/unit)
}
// Small arithmetic checks for deletion and choice of the five anchors.
function bin(n,k){let v=1;for(let j=0;j<k;j++)v=v*(n-j)/(j+1);return v}
for(const n of [8,9]){
 const need=seq(Math.min(n,5)+1).map(b=>bin(n,5)-bin(b,5)-bin(b,4)*(n-b))
 console.log('mixed demand by anchor count',n,need)
 if(n===9)assert.equal(Math.min(...need),105)
}
const orders=[...seq(13)]
let lost=0
for(const k of [4,5]){
 const s=orders.slice(0,k)
 const count=choose(orders,5).filter(B=>s.filter(j=>!B.includes(j)).length<2-(5-k)).length
 assert.equal(count,k===4?9:41)
 lost=Math.max(lost,count)
}
assert.equal(bin(13,5)-15*lost,672)
console.log('full rank lower bound',2*6+3,'mixed',2*5+4,'anchor choices preserving 15 rows >=',672)
function choose(a,k){
 if(!k)return [[]]
 return a.flatMap((x,i)=>a.length-i<k?[]:choose(a.slice(i+1),k-1).map(t=>[x,...t]))
}
