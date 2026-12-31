// Run with Node.js. Bounded exact integer checks for the mutual-list lemma.
import assert from 'node:assert/strict'
const C=n=>n*(n-1)/2
function componentCheck(N){
  const options=[]
  for(let p=2;p<=N;p++){
    options.push([p,false])
    if(p>=3)options.push([p,true])
  }
  let seen=0,used=0,bound=0,witness=''
  function visit(first,remaining,parts){
    seen++
    const E=[],d=Array(N).fill(0)
    let offset=0
    for(const [p,cycle] of parts){
      for(let j=0;j<p-1+Number(cycle);j++){
        const a=offset+j,b=offset+(j+1)%p
        E.push((1<<a)|(1<<b))
        d[a]++;d[b]++
      }
      offset+=p
    }
    const m=d.filter(n=>n===2).length
    const forced=d.filter((_,j)=>E.filter(e=>e>>j&1).filter(e=>
      d[Math.log2(e^(1<<j))]===2).length===2).length
    assert.equal(forced,parts.reduce((s,[n,cy])=>s+(cy?n:Math.max(0,n-4)),0))
    assert.equal(m,parts.reduce((s,[n,cy])=>s+(cy?n:n-2),0))
    const admissible=N===11?forced<=5:!parts.some(([p,cycle])=>p===3&&cycle)
    if(admissible){
      used++
      // Two assigned sides must form an induced matching on their four endpoints.
      const partners=E.map(e=>E.filter(f=>(e&f)===0&&
        E.filter(g=>(g&~(e|f))===0).length===2).length)
      // Second count: forbidden edges are exactly the radius-two neighborhood
      // of the given edge in its path/cycle line graph, including itself.
      const viaDist=[]
      for(const [p,cycle] of parts){
        const len=p-1+Number(cycle)
        for(let j=0;j<len;j++){
          const blocked=cycle?Math.min(5,len):1+Math.min(j,2)+Math.min(len-1-j,2)
          viaDist.push(E.length-blocked)
        }
      }
      assert.deepEqual(partners,viaDist)
      const W=partners.reduce((s,e)=>s+e,0)/2
      const excess=partners.reduce((s,e)=>s+Math.max(0,e-5),0)
      const value=N===11?11*W-24*E.length:excess
      assert(value<=(N===11?13:3)*m)
      if(m&&value/m>bound){
        bound=value/m; witness=parts.map(([p,t])=>(t?'C':'P')+p).join('+')
      }
    }
    for(let j=first;j<options.length;j++){
      const [p]=options[j]
      if(p>remaining)break
      visit(j,remaining-p,parts.concat([options[j]]))
    }
  }
  visit(0,N,[])
  console.log({N,seen,used,bound,witness})
}
componentCheck(11)
componentCheck(12)
const M=[30,30,24,16,18]
for(let d=0;d<=4;d++){
  const t=d+1
  const q=3*C(12)+7*C(t)
  const up=24*q+114*M[d]
  assert(up<11*792)
  console.log('d,t,M,q,upper,target',d,t,M[d],q,up,11*792)
}
// Deleted labels include at most the pivot and the common endpoints
// of all partner edges. At most two partners through one endpoint.
let tests=0
for(let l=4;l<=11;l++)for(let k=1;k<=11;k++){
  const cost=1+(k===1?2:k===2?1:0)
  assert(5*(l-cost)>=(l-1)*Math.min(k,5))
  tests++
}
console.log('weighted survival checks',tests)
const bounds=[]
for(let r=1;r<=13;r++){
  const s=13-r
  const q=4*C(s)+s+4*r*s+4*C(r)
  const m=39-2*r
  const up=5*q+24*m
  assert(up<2*1287)
  bounds.push(up)
}
console.log('upper bounds on twice the total, r=1..13',bounds,'target',2*1287)
// Verify the possible diagonal support patterns in the two lists.
for(let bits=0;bits<16;bits++) {
  const rows=[bits&3,bits>>2]
  const singles=rows.filter(t=>t===1||t===2)
  if(!singles.length)continue
  const count=rows.reduce((n,t)=>n+Number(Boolean(t&1))+Number(Boolean(t&2)),0)
  assert(count<=3&&singles.length<=2)
  if(count===3)assert(singles.length===1)
}
