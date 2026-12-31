// A combinatorial pattern alone, no claim of realization by points.
import assert from 'node:assert/strict'
const masks=[897,340,540,194,298,610,152,610,184,290,540,198,276,529,289,201,540,298,193,610,293,198,340,184,531,515,261,137]
const anchors=[0,1,2,3,4], outer=[5,6,7,8,9,10,11,12]
function pairs(L){return L.flatMap(a=>L.filter(b=>b>a).map(b=>[a,b]))}
function triples(L){return pairs(L).flatMap(([a,b])=>L.filter(c=>c>b).map(c=>[a,b,c]))}
const all=triples(anchors),T=all.filter(t=>!['012','234'].includes(t.join('')))
const label=x=>T[x-5],edges=pairs(anchors),out=pairs(outer)
function has(x,y,[i,j]){
 const k=out.findIndex(([a,b])=>a===Math.min(x,y)&&b===Math.max(x,y))
 const l=edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j))
 assert(k>=0&&l>=0)
 return (masks[k]>>l)&1
}
const deg=(x,y,i)=>anchors.filter(j=>i!==j&&has(x,y,[i,j])).length
for(const [x,y] of out){
 const n=t=>pairs(t).filter(e=>has(x,y,e)).length
 assert.equal(2*n(anchors)-n(label(x))-n(label(y)),6)
 assert(all.every(t=>t===label(x)||t===label(y)||n(t)>0))
 assert(anchors.every(i=>deg(x,y,i)<=3))
}
for(const x of outer)for(const e of edges){
 const g=outer.filter(y=>y!==x&&has(x,y,e)).length
 assert(e.every(i=>label(x).includes(i))?g<=2:g===3)
}
let holes=0
for(const v of triples(outer))for(const e of edges)if(!pairs(v).some(([x,y])=>has(x,y,e))){
 holes++
 assert(e.some(i=>pairs(v).every(([x,y])=>deg(x,y,i)<=2)))
}
console.log('P=U=R=0, maximum degree <= 3, windows without a pair-pair mark:',holes)

