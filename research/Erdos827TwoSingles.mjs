// Independent finite check. 0..3 = +a,-a,+b,-b; 4,5 = c,d.
import assert from 'node:assert/strict'
const set=(...a)=>a.sort().join('')
const tri=[]
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)tri.push(set(i,j,k))
const singles=[0,1,2,3].map(i=>set(i,4,5))
const W=[]
for(const i of [0,1])for(const j of [2,3])W.push(set(i,j,4,5))
const contained=(a,b)=>[...a].every(t=>b.includes(t))
const one=t=>t.filter(s=>s.includes('4')&&!s.includes('5'))
const two=t=>t.filter(s=>s.includes('5')&&!s.includes('4'))
const triples=new Map()
const name=t=>t.slice().sort().join('/')
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if((i>>1)!==(j>>1)){
 triples.set(name([set(i,4,5),set(i^1,j,4),set(i^1,j^1,5)]),'A')
 if(i<j)for(let k of [4,5])triples.set(name([set(i,4,5),set(j,4,5),set(i^1,j^1,k)]),'B')
}
assert.equal(triples.size,16)
let hist={A:0,B:0},covered=0
const used=new Set()
for(let mask=0;mask<16;mask++){
 if((mask&3)===3||(mask&12)===12)continue
 const U=singles.filter((t,i)=>mask>>i&1)
 const V=tri.filter(t=>t.includes('4')&&!t.includes('5'))
 const D=tri.filter(t=>t.includes('5')&&!t.includes('4'))
 const O=tri.filter(t=>!t.includes('5')&&!t.includes('4'))
 const add=[[],...O.map(t=>[t])]
 for(let a of [null,...V])for(let b of [null,...D]) add.push([a,b].filter(Boolean))
 for(const T of new Set(add.map(t=>name(t)).filter(t=>t))){
   const f=U.concat(T.split('/'))
   assert(f.filter(t=>!t.includes('4')).length<=1&&f.filter(t=>!t.includes('5')).length<=1)
   if(!W.every(w=>f.some(t=>contained(t,w))))continue
   covered++
   let hit=false
   for(const [k,l] of triples)if(k.split('/').every(t=>f.includes(t))){
     used.add(k);hit=true;hist[l]++
   }
   assert(hit)
 }
 assert(!W.every(w=>U.some(t=>contained(t,w))))
}
assert.equal(used.size,16)
let n=0
for(const [k,l] of triples){
 const count=k.split('/').map(t=>3+[...t].filter(i=>Number(i)>=4).length).reduce((a,b)=>a*b)
 assert.equal(count,l==='A'?80:100)
 n+=count
}
assert.equal(n,1440)
console.log('Valid hit sets',covered,'minimal covers',used.size,'A,B inclusions',hist,'labeled systems',n)

