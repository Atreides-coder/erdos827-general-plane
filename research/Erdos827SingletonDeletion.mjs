// Exact integer checks for the singleton deletion bound. Node.js, no external packages.
import assert from 'node:assert/strict'
const bits=n=>n?1+bits(n&(n-1)):0
const C=n=>n*(n-1)/2
function parts(n,m=n) {
  if(!n)return [[]]
  let arr=[]
  for(let i=Math.min(n,m);i>0;i--)for(const a of parts(n-i,i))arr.push([i,...a])
  return arr
}
// Each bit of a state is an unordered pair of positions that already shared a circle.
function packing(groups){
  let l=0
  const masks=groups.map(size=>{
    const b=((1<<size)-1)<<l
    l+=size
    return b
  })
  const cost=a=>{
    let t=0,j=0
    for(let k=0;k<=groups.length;k++)for(let i=0;i<k;i++){
      if((a>>i&1)&&(a>>k&1))t|=1<<j
      j++
    }
    return t
  }
  let dp=new Map([[0,0]])
  for(let i=0;i<11;i++){
    // Pivot i is itself one of the l deletion labels exactly when i<l.
    const ops=new Map()
    for(let lost=0;lost<1<<l;lost++){
      if(i<l&&!(lost>>i&1))continue
      const other=bits(lost)-Number(i<l)
      if(other>2)continue
      const w=[5,2,1][other]
      let s=1 // original position
      masks.forEach((a,b)=>{if(a&~lost)s|=2<<b})
      for(let b=s;b;b=(b-1)&s)if(b&1){
        const c=cost(b)|cost(s^b)
        if((ops.get(c)??0)<w)ops.set(c,w)
      }
    }
    const nx=new Map(dp)
    for(const [c,w] of ops)for(const [a,b] of dp)
      if(!(a&c)&&(nx.get(a|c)??0)<b+w)nx.set(a|c,b+w)
    dp=nx
  }
  return Math.max(...dp.values())
}
for(const n of [4,5])for(const a of parts(n,2)){
  const w=packing(a)
  assert(w<=(n===4?27:20))
  console.log('deletion groups',a.join('+'),'5b <=',w)
}
// Projection of any six mirror supports onto the five deletion labels.
// A projected record can repeat when its base avoids the labels.
function mirrorBound(){
  const opts=[]
  for(let b=0;b<32;b++)if(bits(b)<=2)
    for(let s=0;s<32;s++)if((s&b)===b&&bits(s^b)<=1)opts.push({b,s})
  function ok(a,b){
    return !(a.b&b.b)||(bits(a.b)===2&&bits(b.b)===2&&bits(a.s)===3&&bits(b.s)===3&&(a.s|b.s)===31)
  }
  let tests=0
  function visit(A,start){
    if(A.length===6){
      tests++
      const group=[1,2,4,8,16]
      for(let i=0;i<5;i++)for(let j=0;j<i;j++)
        if(A.filter(e=>!(e.s&(1<<i|1<<j))).length>=2){
          const c=group[i]|group[j]
          for(let k=0;k<5;k++)if(group[k]&c)group[k]=c
        }
      assert(group.some(c=>bits(c)>=3))
      return
    }
    for(let i=start;i<opts.length;i++)if(A.every(e=>ok(e,opts[i])))visit(A.concat(opts[i]),i)
  }
  visit([],0)
  assert.equal(tests,745849)
  console.log('six mirror projections checked',tests)
}
mirrorBound()
// Induced matching sizes, counted both by endpoints and by edge distance.
function checkGraphs(n){
  const options=[]
  for(let i=2;i<=n;i++){
    options.push([i,0])
    if(i>=(n===12?5:3))options.push([i,1])
  }
  let count=0
  function visit(parts,start,free){
    const edges=[],blocked=[]
    let offset=0,m=0,h=0
    for(let [p,c] of parts){
      m+=p-2+2*c
      h+=c?p:Math.max(0,p-4)
      const len=p-1+c
      for(let j=0;j<len;j++){
        edges.push((1<<(offset+j))|(1<<(offset+(j+1)%p)))
        blocked.push(c?Math.min(5,len):1+Math.min(2,j)+Math.min(2,len-j-1))
      }
      offset+=p
    }
    if(n===12||h<=4){
      count++
      const q=edges.length
      const ks=edges.map(e=>edges.filter(f=>!(e&f)&&edges.every(g=>g===e||g===f||(g&~(e|f)))).length)
      assert.deepEqual(ks,blocked.map(k=>q-k))
      if(n===12)assert(ks.reduce((v,k)=>v+Math.max(0,k-5),0)<=2*m)
      else assert(11*ks.reduce((a,b)=>a+b,0)<=48*q+26*m)
    }
    for(let j=start;j<options.length&&options[j][0]<=free;j++)
      visit(parts.concat([options[j]]),j,free-options[j][0])
  }
  visit([],0,n)
  console.log('component bounds on',n,'vertices',count)
}
checkGraphs(11)
checkGraphs(12)
function limits(c,p){
 const t=Math.min(c-p,Math.floor(c/3))
 return C(p)+C(Math.min(p,c-p+1))+3*t+Math.floor((c-3*t)/2)
}
function check(a) {
 const b=13-a
 let count=0,max=-1,st
 function visit(ns,ds,bonus,pmax){
  if(ns.length) {
    let [c,...rest]=ns
    for(let p=0;p<=Math.min(c,6);p++)visit(rest,ds.concat([[c,p]]),bonus+limits(c,p),Math.max(pmax,p))
    return
  }
  count++
  let t=Math.min(5*b,a*b-Math.max(0,pmax-1)*Math.max(0,b-6+pmax))
  const Q10=10*(312-C(a)+bonus+t)+18*a+7*(5*b-t)
  const bound4=Q10+44*Math.floor((6*a+5*b)/2)
  assert(bound4<4*1287); if(max<bound4){max=bound4;st=[ds,t,bonus]}
 }
 for(const ns of parts(a))visit(ns,[],0,0)
 return [a,count,max,max/4,st]
}

for(let a=0;a<=13;a++){
  const [,count,bound]=check(a)
  console.log('A size, states, 4 times upper bound',a,count,bound)
}
// Endpoints in D have degree <= 4 for d=3 and <= 3 for d=4.
// Count all possible neighbor supports through each endpoint, with
// repetition only for different old bottom vertices.
for(const d of [3,4])for(const inside of [false,true]){
  const full=(1<<d)-1
  const x=inside?1:0
  let mx=0,maxCross=0
  function star(rows,y){
    mx=Math.max(mx,rows.length)
    if(inside)maxCross=Math.max(maxCross,rows.filter(a=>!(a.b&full&~x)).length)
    for(let v=y;v<11;v++){
      const b=x|(v<d?1<<v:0)
      for(const k of [-1,...Array.from({length:d},(_,j)=>j)]){
        if(k>=0&&(b>>k&1))continue
        const s=b|(k<0?0:1<<k)
        if(rows.every(e=>(e.s|s)===full))star([...rows,{s,b}],v+1)
      }
    }
  }
  star([],inside?1:0)
  assert(mx<=(inside?7-d:6-d))
  if(d===4&&inside)assert(maxCross<=1)
  console.log('critical set, inside, degree cap',d,inside,mx)
}
for(let b=0;b<=4;b++)assert(Math.floor((12+b)/2)+Math.floor((7-Math.ceil(b/2))/2)<=10)
for(const [t,M] of [[2,30],[3,28],[4,24]]){
  const q=3*C(12)+7*C(t)
  const up=24*q+114*M
  assert(up<8712)
  console.log('12-point contradiction',t,M,q,up,'<',8712)
}
// Strengthening to two partners. Check the twelve-point counting estimates.
function twelvePointGraphs(){
 const comps=[]
 for(let p=2;p<=11;p++)for(let c=0;c<=Number(p>=3);c++)comps.push([p,c])
 let counts=[0,0]
 function visit(A,k,room){
   let edges=[],blocked=[],m=0,forced=0,offset=0
   for(const [n,c] of A){
     const len=n-1+c
     m+=n-2+2*c
     forced+=c?n:Math.max(0,n-4)
     for(let j=0;j<len;j++){
       edges.push((1<<(offset+j))|(1<<(offset+(j+1)%n)))
       blocked.push(c?Math.min(5,len):1+Math.min(j,2)+Math.min(len-1-j,2))
     }
     offset+=n
   }
   if(forced<=5){
     counts[0]++
     const q=edges.length
     const ks=edges.map(e=>edges.filter(f=>!(e&f)&&edges.every(g=>g===e||g===f||(g&~(e|f)))).length)
     assert.deepEqual(ks,blocked.map(k=>q-k))
     const twice=ks.reduce((a,b)=>a+b,0)
     assert(11*twice<=48*q+26*m)
     if(!A.some(([n,c])=>n===3&&c)){
       counts[1]++
       assert(11*twice<=48*q+20*m)
     }
   }
   for(let j=k;j<comps.length&&comps[j][0]<=room;j++)visit([...A,comps[j]],j,room-comps[j][0])
 }
 visit([],0,11)
 console.log('t<=5, all and triangle-free',counts)
}
twelvePointGraphs()
for(let d=3;d<=4;d++){
 let maxEdges=0
 for(let cross=0;cross<=(d===3?6:4);cross++)
   for(let inn=0;inn<=C(d);inn++)
     for(let outer=0;outer<=Math.floor((11-d)/2);outer++){
       if(d===4&&2*inn+cross>12-cross)continue
       maxEdges=Math.max(maxEdges,inn+cross+outer)
     }
 assert.equal(maxEdges,d===4?9:13)
 let maxUpper=0
 for(let t=0;t<=d+1;t++)for(let L=0;L<=12-t;L++){
   const m=Math.floor((maxEdges*t+L)/2)
   const q=3*C(12)+7*C(t)-Math.ceil((3*(12-t)+4*L)/2)
   const upper=24*q+(d===4?108:114)*m
   assert(upper<8712)
   maxUpper=Math.max(maxUpper,upper)
 }
 console.log('two partners: d, mirror bound, upper',d,maxEdges,maxUpper)
}
for(let t=0;t<=3;t++){
  const m=12-t+6*C(t)
  const upper=24*(3*C(12)+7*C(t))+114*m
  assert(upper<8712)
  if(t===3)console.log('two partners: d=2, upper',upper)
}
// Eleven-point induced table. Enumerate only unlabelled sizes of paths
// and cycles for the abstract maximum-degree-two inequality, then build
// the adjacency matrix to count actual induced pairs directly.
{
 const components=[]
 for(let v=10;v>=2;v--)for(let e=v;e>=v-1;e--)if(e!==2||v!==2)components.push({v,e})
 const counts=[0,0,0,0,0]
 let nine=0
 function checkGraph(pos,free,edges){
   const deg=Array(10).fill(0)
   for(const e of edges)for(const i of e)deg[i]++
   const forced=deg.filter((k,i)=>k===2&&edges.filter(e=>e.includes(i)).every(e=>e.every(j=>deg[j]===2))).length
   const m=deg.filter(k=>k===2).length,q=edges.length
   let W=0
   for(let a=0;a<q;a++)for(let b=0;b<a;b++){
     const nodes=new Set([...edges[a],...edges[b]])
     if(nodes.size===4&&edges.filter(e=>e.every(i=>nodes.has(i))).length===2)W++
   }
   if(free>=3 && forced===0)assert(W<=q+m)
   if(free>=2 && forced<=1)assert(4*W<=6*q+m)
   if(free>=1 && forced<=1){nine++;assert(2*W<=3*q+3*m)}
   for(let t=forced;t<=4;t++){
     counts[t]++
     assert(6*W<=12*q+(t<=2?3:5)*m)
   }
   for(let j=pos;j<components.length;j++){
     const {v,e}=components[j]
     if(v>free)continue
     const extra=Array.from({length:e},(_,i)=>[free-1-i,free-1-(i+1)%v])
     checkGraph(j,free-v,edges.concat(extra))
   }
 }
 checkGraph(0,10,[])
 assert.deepEqual(counts,[23,29,35,49,62])
 assert.equal(nine,23)
 console.log('nine-vertex graph test',nine)
 console.log('eleven-point graph test',counts)
}
