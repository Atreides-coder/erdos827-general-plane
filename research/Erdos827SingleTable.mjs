// An abstract coloring, not a coordinate construction.
// Run the old interval certificate for the 12-point control before the checks below.
import './Erdos827EightDirect.mjs'
import assert from 'node:assert/strict'
const seq=n=>Array.from({length:n},(_,j)=>j)
function choose(A,k) {
  if(k===0) return [[]]
  return A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(b=>[x,...b]))
}
const id=A=>A.slice().sort((a,b)=>a-b).join('')
const label=x=>x>>1
const old=new Set(['024','035','123','145'])
const remaining=choose(seq(6),2).filter(e=>![...old].some(t=>e.every(i=>t.includes(i))))
assert.deepEqual(remaining,[[0,1],[2,5],[3,4]])
const plane=new Set([...old,...remaining.map(x=>id([...x,6]))])
for(const e of choose(seq(7),2))
  assert.equal([...plane].filter(t=>e.every(i=>t.includes(i))).length,1)
function col(T,lines=plane){
  const key=id(T.map(label))
  return lines.has(key)?'K':key
}
function hits(A){
  return choose(choose(A,3),2).filter(([a,b])=>col(a)===col(b))
}
for(const T of choose(seq(12),3))assert.equal(col(T),col(T,old))
for(const n of [12,13]){
  const V=seq(n)
  let max=0, marks=0, unmarked=0, good=0
  for(const e of choose(V,2)){
    const list=V.filter(x=>!e.includes(x)).map(x=>col([...e,x]))
    for(const k of new Set(list))max=Math.max(max,list.filter(x=>x===k).length)
  }
  assert.equal(max,2)
  for(const W of choose(V,4)){
    const h=hits(W)
    for(const k of new Set(choose(W,3).map(t=>col(t))))
      assert.ok(choose(W,3).filter(t=>col(t)===k).length<=2)
    assert.equal(h.length===0,new Set(W.map(label)).size===4)
    marks+=Number(h.length>0)
  }
  for(const W of choose(V,5)){
    const h=hits(W)
    if(!h.length)good++
    if(choose(W,4).every(U=>hits(U).length===0)){
      unmarked++
      assert.equal(h.length,1)
      assert.equal(col(h[0][0]),'K')
      assert.equal(new Set(h[0].flat()).size,5)
    }
  }
  assert.equal(good,0)
  assert.equal(unmarked,n===12?192:432)
  console.log({n,marks,max,unmarked,good,all:choose(V,5).length})
}
// Center line 024, alternates replace each of these three slots.
// Use one single flip on each of the other six lines and five on the center line.
const core=seq(7).map(j=>2*j)
const l0='024'
const ls=[...plane].map(l=>[...l].map(i=>core[+i]))
const center=ls[0]
assert.equal(id(center.map(label)),l0)
const extra=ls.slice(1).map(L=>L.map(i=>center.includes(i)?i+1:i))
for(const mask of [1,2,4,3,5])extra.push(center.map((i,j)=>i+((mask>>j)&1)))
assert.equal(extra.length,11)
function witness(T){
  const U=ls.find(V=>new Set([...T,...V]).size===5 &&
       new Set([...T,...V].map(label)).size===5)
  assert.ok(U)
  const W=[...new Set([...T,...U])]
  assert.equal(hits(W).length,1)
  assert.equal(col(T),'K')
  assert.equal(col(U),'K')
  return W.sort((a,b)=>a-b).join(',')
}
assert.equal(new Set(extra.map(witness)).size,11)
console.log('11 extra comparisons, all on different unmarked five-sets')
// Check an ordering-independent mod-2 certificate. Each row contains a
// nonline triple and two possible fourth labels completing a Fano line.
const proof='02345 02536 02614 03426 03645 04612 05623 12435 12546 12603 13426 13624 14605 15624'
const four=new Set(), difference=new Set()
const flip=(S,k)=>{if(!S.delete(k))S.add(k)}
let neg=0
for(const entry of proof.split(' ')){
  const T=[...entry.slice(0,3)]
  assert.ok(!plane.has(id(T)))
  for(const a of entry.slice(3)){
    assert.ok(!T.includes(a))
    const options=T.filter(d=>plane.has(id([a,...T.filter(e=>e!==d)])))
    assert.equal(options.length,1)
    const d=options[0]
    flip(four,id([...T,a]))
    flip(difference,id([a,d]))
    if(d<a)neg++
  }
}
assert.equal(four.size+difference.size,0)
assert.equal(neg%2,1)
console.log('Parity certificate: 28 terms, reversed factors',neg)
// At most one double switch for each of the seven lines in real geometry.
const active=core.slice(0,6)
let doubles=0
for (const [a,b] of choose(active,2)){
  const k=ls.find(L=>L.includes(a)&&L.includes(b)).find(j=>j!==a&&j!==b)
  assert.equal(col([a+1,b+1,k]),'K')
  doubles++
}
assert.equal(doubles,15)
console.log("Abstract table: simultaneous double switches",doubles,"real upper bound 7")
// If seven r-triples have two shared-edge pairs whose four-sets overlap
// in three points, normalize the first pair to 012,013. Swaps 0/1 and
// 2/3 leave two possible intersections for the second four-set.
const tri=choose(seq(7),3)
const contains=(A,B)=>B.every(i=>A.includes(i))
const union=(A,B)=>[...new Set([...A,...B])]
let tested=0
const attainable=new Set()
for(const D of [[0,1,2,4],[0,2,3,4]]){
  for(const [t,u] of choose(choose(D,3),2)){
    const seed=[...new Map([[0,1,2],[0,1,3],t,u].map(a=>[id(a),a])).values()]
    const other=tri.filter(a=>seed.every(b=>union(a,b).length>=5))
    for(const rest of choose(other,7-seed.length)){
      const W=[...seed,...rest]
      const pairs=choose(W,2).map(([a,b])=>union(a,b))
      if(pairs.filter(q=>q.length===4).length!==2)continue
      const covered=new Set(pairs.filter(q=>q.length===5&&!contains(q,[0,1,2,3])&&!contains(q,D)).map(id))
      tested++
      attainable.add(covered.size)
      assert.ok(covered.size<16)
    }
  }
}
assert.ok(tested)
console.log('Two overlapping marks, normalized cases, possible coverage',tested,[...attainable])
