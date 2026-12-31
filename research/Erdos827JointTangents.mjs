// Exact finite part of the eight-point differential lemma. No geometry library.
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,i)=>i)
function choose(a,k){
 if(!k)return [[]]
 return a.flatMap((x,i)=>a.length-i>=k?choose(a.slice(i+1),k-1).map(t=>[x,...t]):[])
}
const edges=choose(seq(7),2)
const disjoint=(e,f)=>e.every(x=>!f.includes(x))
const summary=new Map()
let graphs=0, plans=0
// For every used triangle iab, either it is not in a mark, or its unique
// marked partner is iad (equally ibd). The observer pair is then b,d.
// Count costs in quarters. Charge a mark 2, an active non-observer slot 9.
// Each unmarked triangle use receives 6, paid across its at most 3 uses.
for(let q=2;q<=4;q++)for(const E of choose(edges,q)){
 const count=seq(7).map(j=>E.filter(e=>e.includes(j)).length)
 if(Math.max(...count)>2||E.some(e=>e.every(x=>count[x]===2)))continue
 const partners=E.map(e=>E.findIndex(f=>e!==f&&!disjoint(e,f)))
 const paths=count.filter(x=>x===2).length
 const options=E.map(([x,y],j)=>{
  const p=partners[j]
  if(p>=0){
   const b=E[p].includes(x)?x:y
   return [{base:b,obs:[...new Set([...E[p],x,y])].filter(u=>u!==b).sort(),cost:j<p?11:0}]
  }
  const a=[{base:-1,obs:[],cost:6}]
  for(const z of seq(7))if(z!==x&&z!==y)for(const b of [x,y])
   a.push({base:b,obs:[b===x?y:x,z].sort(),cost:2})
  return a
 })
 graphs++
 function visit(rows){
  const j=rows.length
  if(j<q){
   for(const opt of options[j]){
    if(opt.base>=0&&rows.some((r,h)=>r.base>=0&&partners[j]!==h&&(
      !disjoint(r.obs,opt.obs)||(r.obs.includes(opt.base)&&opt.obs.includes(r.base))
    )))continue
    visit([...rows,opt])
   }
   return
  }
  const allowed=choose(seq(q),2).filter(([a,b])=>{
   if(!disjoint(E[a],E[b]))return false
   const union=[...E[a],...E[b]]
   return !rows.some(r=>union.includes(r.base)&&r.obs.every(t=>union.includes(t)))
  })
  if(new Set(allowed.flat()).size!==q)return
  const cost=rows.reduce((s,r)=>s+r.cost,0)
  const key=[q,paths,allowed.length].join('/')
  summary.set(key,Math.min(summary.get(key)??1e6,cost))
  assert(cost>=4*allowed.length,JSON.stringify({E,rows,allowed,cost}))
  plans++
 }
 visit([])
}
console.log('labeled graphs, maximal partner plans',graphs,plans)
console.log('edges / 3-vertex paths / windows : minimum quarter cost')
for(const [k,v] of [...summary].sort())console.log(k,v)
const N=8*3
for(let M=0;M<=N/2;M++)assert.equal(4*M+(2*M+9*(N-2*M))/4,54)
console.log('max coverage for each mark count 0..12:',54,'required:',choose(seq(8),5).length)
// Polynomial cancellation in both directions at a=(1,0).
for(let s=-30;s<=30;s++)for(let t=-30;t<=30;t++)
 assert((1+s*s)*t+2*s-(1+t*t)*s-2*t===(s-t)*(1+s*t))
console.log('angular cancellation checked on a 61 x 61 integer grid (degree <= 2 in each variable)')
