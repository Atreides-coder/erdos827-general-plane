// Finite checks for the proof. No coordinate discretization.
import assert from 'node:assert/strict'
const choose2=n=>n<2?0:n*(n-1)/2
let links=0, tight=[]
for(let u=0;u<=6;u++) for(let v=0;v<=4;v++)for(let w=0;w<=3;w++){
  if(2*u+3*v+4*w>12)continue
  let edges=[],n=0
  for(const [a,b] of [[2,u],[3,v],[4,w]])for(let i=0;i<b;i++){
    for(let j=0;j<a-1;j++)edges.push([n+j,n+j+1])
    n+=a
  }
  const m=v+2*w,q=edges.length
  let pairs=0
  for(let i=0;i<q;i++)for(let j=0;j<i;j++){
    const s=new Set([...edges[i],...edges[j]])
    if(s.size===4 && edges.filter(t=>t.every(x=>s.has(x))).length===2)pairs++
  }
  assert.equal(pairs,choose2(q)-m-w)
  const extra=Number(v===4)
  const slack=10*q+3*m+4*extra-4*pairs
  assert(slack>=0)
  if(!slack)tight.push([u,v,w])
  links++
}
console.log({links,tight})
let counts=0
for(let v=0;v<=13;v++)for(let h=0;h<=13-v;h++)for(let u=0;u<=13-v;u++){
  let four=10*(351+3*v-2*u)+21*(78-2*v-h)+6*(v+h+u)
  assert.equal(four,5148-6*v-15*h-14*u)
  counts++
}
console.log({counts})
// All possible families of false-circle concurrences of >=3 among six.
// For each block of size t, at most one additional true record. Include all
// remaining pairs as blocks, even when there is no real second intersection.
const bits=x=>x?bits(x&(x-1))+1:0
const subsets=(s,k)=>Array.from({length:64},(_,i)=>i).filter(i=>bits(i)===k&&(i&s)===i)
const blocks=[...subsets(63,3),...subsets(63,4)]
let families=0,maxCovered=0
function visit(start,pack){
  families++
  let all=pack.concat(subsets(63,2).filter(p=>!pack.some(s=>(p&s)===p)))
  // Given the false blocks, a triple with two indices in a block is covered
  // only by that pair or one of the other two pairs. Overestimate freely.
  if(!pack.some(b=>bits(b)===4)){
    const cap=all.reduce((n,b)=>n+(bits(b)===3?4:1),0)
    assert(cap<20)
    maxCovered=Math.max(maxCovered,cap)
  }else{
    const b=pack.find(b=>bits(b)===4)
    for(const j of subsets(63^b,1)){
      const need=subsets(b,2).length, sources=subsets(b,1).length
      assert(need>sources)
    }
  }
  for(let i=start;i<blocks.length;i++)if(pack.every(t=>bits(t&blocks[i])<=1))
    visit(i+1,pack.concat(blocks[i]))
}
visit(0,[])
console.log({families,maxCoveredWithoutFour:maxCovered})
// Check the small combinatorial step in the chain lemma: initial four points,
// 3-4 rows there, remaining rows each include both new points 4 and 5.
// Include every possible two-element row; no use of a particular geometry.
let patterns=0
function pick(list,k){
  if(!k)return [[]]
  return list.flatMap((a,i)=>pick(list.slice(i+1),k-1).map(r=>[a,...r]))
}
function chain(rows,used=0,depth=0){
  if(depth===4)return true
  return rows.some(r=>(r&~used)&&chain(rows,used|r,depth+1))
}
for(const n of [3,4])for(const a of pick([...subsets(15,3),...subsets(15,2)],n))
  for(const b of pick([48,49,50,52,56],6-n)){
    const f=a.concat(b)
    if(f.filter(i=>bits(i)===2).length>1)continue
    assert(chain(f));patterns++
  }
console.log({patterns})
for(let n of [12,13]){
 const F=(n-1)*(n-2)*(n-3)*(n-4)/24
 const pivot=choose2(n-1)*(Math.floor((n-1)/2)-1)/2
 const records=Math.ceil((F-pivot)/(2*Math.floor((n-3)/2)))
 const star=Math.ceil(2*records/(n-1))
 assert(star>=6)
 console.log({n,F,pivot,records,star})
}

