// Independent finite checks of the incidence arguments, without coordinates.
import assert from 'node:assert/strict'
const bit=i=>1<<i
const count=x=>x?1+count(x&(x-1)):0
const ids=mask=>Array.from({length:13},(_,i)=>i).filter(i=>mask&bit(i))
const subsets=(mask,k)=>{
 const out=[]
 for(let a=mask;a;a=(a-1)&mask)if(count(a)===k)out.push(a)
 return out
}
const C=(n,k)=>k===0?1:subsets(bit(n)-1,k).length
// Cover every family of distinct marked four-point supports on six labels.
const supports=subsets(63,4),hist=Array(5).fill(0)
for(let code=1;code<bit(15);code++){
 let common=63,union=0,deg=Array(6).fill(0)
 for(let j=0;j<15;j++) if(code&bit(j)){
   const a=supports[j]
   common&=a;union|=a
   for(let k=0;k<6;k++)if(a&bit(k))deg[k]++
 }
 hist[count(common)]++
 if(count(common)<=1)assert(deg.filter(x=>x>=2).length>=5)
 if(count(common)>=2&&count(code)>1)assert(count(union)>=5)
}
console.log('support intersections of sizes 0..4',hist)
// A selected equality is stored as two triangles joined in a DSU.
// If e,f are both unrecoverable, their personal sets of chords have
// size <= 1. Any implied equality with a shared edge needs a marked support.
for(const marked of [0,15]){
 const weak=48,old=63
 const windows=subsets(old,5).filter(w=>!marked||(w&marked)!==marked)
 const choices=windows.map(w=>{
   const out=[]
   for(const i of ids(w)){
     const p=bit(i),other=w^p
     for(const a of subsets(other,2)){
       const b=other^a
       if(a>b)continue
       const u=a|p,v=b|p
       const record=ids(weak&w&~p).map(k=>[k,((u&bit(k))?u:v)^bit(k)])
       out.push({u,v,record})
     }
   }
   return out
 })
 let leaves=0,visited=0
 function search(j,chords,dsu){
   visited++
   if(j===choices.length){leaves++;return}
   for(const {u,v,record} of choices[j]){
     if(record.some(([k,c])=>chords[k]&&chords[k]!==c))continue
     const first=dsu[u],second=dsu[v]
     if(first!==second){
       const A=tri.filter(t=>dsu[t]===first),B=tri.filter(t=>dsu[t]===second)
       if(A.some(a=>B.some(b=>count(a|b)===4&&(a|b)!==marked)))continue
     }
     const next={...chords}
     for(const [k,c] of record)next[k]=c
     search(j+1,next,dsu.map(h=>h===second?first:h))
   }
 }
 const tri=subsets(old,3)
 search(0,{},Array.from({length:64},(_,i)=>i))
 assert.equal(leaves,0)
 console.log('marked support, compared states, survivors',marked,visited,leaves)
}
// All path families on seven vertices with <=1 vertex having two neighbors
// of degree two. Count induced edge pairs by constructing the graph.
let graphs=0
function paths(left,lo,edges,t){
 if(t>1)return
 const deg=Array(7).fill(0)
 for(const a of edges)for(const j of ids(a))deg[j]++
 const m=deg.filter(x=>x===2).length
 let w=0
 for(const a of edges)for(const b of edges)
   if(a<b&&!(a&b)&&edges.filter(c=>(c&(a|b))===c).length===2)w++
 assert(w<=edges.length+m)
 graphs++
 for(let n=lo;n<=left;n++)
   paths(left-n,n,edges.concat(Array.from({length:n-1},(_,i)=>3<<(left-n+i))),t+Math.max(0,n-4))
}
paths(7,2,[],0)
console.log('seven vertex graphs checked',graphs)
assert(28+6*2<56)
for(let t=2;t<=8;t++){
 const T=bit(t)-1
 const extra=subsets(255,6).filter(s=>count(s&T)>=4).length
 const avoid=subsets(255,3).filter(s=>!(s&T)).length
 const bound=28+extra+avoid
 assert(bound<56||t>=6&&bound===56&&extra===28)
 console.log('t, exceptional upper, excluded triples upper',t,extra,bound)
}
for(const n of [9,13]){
 const per=Math.ceil(4*(n-5)/6)
 const full=bit(n)-1
 const incidence=subsets(full,5).reduce((s,B)=>s+count(full^B),0)
 assert.equal(incidence,6*C(n,6))
 console.log('ambient size, direct positions guaranteed',n,per)
}
assert.equal(Math.ceil((4*C(13,6)-5*C(13,5))/3),143)
const bySize=Array.from({length:6},(_,j)=>C(6,j)*C(5,5-j))
assert.equal(bySize.slice(2).reduce((a,b)=>a+b),431)
assert.equal(1+30+431+2*C(11,4)+C(11,3),1287)
assert.equal(8*8*4*4*2*2,4096)
console.log('eleven-point window histogram',bySize,'full count',1287)
