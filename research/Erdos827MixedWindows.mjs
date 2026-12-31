// Only the 280 pair-pair and 280 singleton-triple flags are used in the CNF.
import fs from 'node:fs'
import assert from 'node:assert/strict'
const v=Number(process.argv[2])
const sparse=process.argv[4]==='onlyA'
assert(v===1||v===9)
if(sparse)assert.equal(v,1)
const L=n=>Array.from({length:n},(_,i)=>i),P=L(5),Q=L(8).map(i=>5+i)
function C(a,r){return !r?[[]]:a.flatMap((x,i)=>C(a.slice(i+1),r-1).map(t=>[x,...t]))}
const b=C(P,3),ed=C(P,2),T=b.filter((t,i)=>i!==0&&i!==v)
const ids=new Map(),c=[]
const z=(...p)=>{const k=p.sort((a,b)=>a-b).join('-');if(!ids.has(k))ids.set(k,ids.size+1);return ids.get(k)}
const inside=(e,t)=>e.every(i=>t.includes(i))
let counter=[0,0,0,0,0]
for(let i of Q)for(let e of ed){
 const r=inside(e,T[i-5])
 const f=Q.filter(a=>a!==i).map(a=>z(i,a,...e))
 c.push(...C(f.map(x=>-x),r?3:4))
 if(!r)c.push(...C(f,5))
}
for(let [i,j] of C(Q,2)){
 const a=T[i-5],d=T[j-5],E=ed.map(e=>z(...e,i,j))
 for(let t of b)if(t!=a&&t!=d)c.push(C(t,2).map(e=>z(...e,i,j)))
 let sel=[],low=0
 for(let g=0;g<1024;g++){
  const F=ed.filter((e,k)=>g>>k&1),num=t=>F.filter(e=>inside(e,t)).length
  const miss=b.filter(t=>t!==a&&t!==d&&!num(t)).length
  const w=2*F.length-num(a)-num(d)
  // Explicit local lower bound with arbitrary uncovered mixed windows.
  assert(w+2*miss>=(miss?6:4))
  if(miss)continue
  if(w<6){
   low++
   assert((F.length===4&&w===4)||(F.length===5&&w===5))
   const u=num(a)===3?a:d
   assert.equal(num(u),3)
   assert(F.some(e=>e.every(k=>!u.includes(k))))
   continue
  }
  if(w!==6)continue
  let x=z(100+i,200+j,g+300)
  sel.push(x)
  for(let k=0;k<E.length;k++)c.push([-x,(g>>k&1)?E[k]:-E[k]])
 }
 assert.equal(low,6)
 const h=a.filter(k=>d.includes(k)).length
 assert.equal(sel.length,h===1?25:32)
 counter[h]++
 c.push(sel)
}
if(!sparse)for(let t of C(Q,3))for(let e of ed)c.push(C(t.concat(e),4).map(p=>z(...p)))
if(!sparse)for(let i of P)for(let [x,y] of C(Q,2))c.push(...C(P.concat(Q).filter(j=>j!==i&&j!==x&&j!==y).map(j=>-z(i,j,x,y)),4))
assert.equal(counter[1]+counter[2],28)
assert.equal(ids.size,(sparse?280:560)+25*counter[1]+32*counter[2])
console.log("unused triples",b[0].join(""),b[v].join(""),"pair counts",counter.slice(1,3),"variables",ids.size,"clauses",c.length)
fs.writeFileSync(process.argv[3],'p cnf '+ids.size+' '+c.length+'\n'+c.map(a=>a.join(" ")+" 0").join("\n")+"\n")
