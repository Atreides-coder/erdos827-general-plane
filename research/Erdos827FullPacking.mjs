// Classify the fully covered pairs case of a 13-point 3-packing.
// All operations concern small integers (subset masks), not plane coordinates.
import assert from 'node:assert/strict'
const all=8191
const bits=Array.from({length:8192},(_,m)=>{
  let a=[]
  while(m){
    let t=m&-m
    a.push(t)
    m^=t
  }
  return a
})
const pop=bits.map(a=>a.length)
const sets=k=>bits.map((a,i)=>i).filter(q=>pop[q]===k)
const pair=sets(2),tr=sets(3),qs=sets(4),xs=sets(6),ys=sets(7)
function stats(A){let c={};for(let t of A)c[t]=(c[t]||0)+1;return c}

// Complete the prescribed triples through points 0 and 1 to an STS(13).
function get(trips){
 let pairs=pair.filter(p=>trips.every(t=>p&~t))
 let allowed=tr.filter(t=>trips.every(u=>pop[u&t]<2))
 let vars=pairs.map(p=>allowed.filter(t=>!(p&~t)))
 let used=new Int8Array(8192),list=[]
 function r(k){
   if(k===pairs.length/3){
     assert.equal(trips.length,26)
     list.push(trips.slice())
     return
   }
   let D=null
   for(let j=0;j<pairs.length;j++)if(!used[pairs[j]]){
     let d=vars[j].filter(t=>bits[t].every(v=>!used[t^v]))
     if(!d.length)return
     if(!D||D.length>d.length)D=d
   }
   for(let t of D){
     trips.push(t)
     for(let v of bits[t])used[t^v]=1
     r(k+1)
     trips.pop()
     for(let v of bits[t])used[t^v]=0
   }
 }
 r(0)
 return list
}
let opt=[3,4,5,6,7,8,9,10,11,12],first=Array.from({length:6},(_,i)=>1|(6<<(2*i)))
let rows=[]
// Two alternating perfect matchings on ten points: one 10-cycle or a 4- and a 6-cycle.
for(let split of [0,4]){
 let m=first.slice()
 for(let j=1;j<10;j+=2)m.push(2| (1<<opt[j])| (1<<opt[j+1===10?split:j+1===split?0:j+1]))
 let q=get(m)
 console.log('split',split,'STS completions',q.length)
 rows.push(...q)
}
assert.equal(rows.length,440)

// Discard a system only upon checking a permutation onto an earlier representative.

function sig(t){
 let plus=Array(8192)
 for(let v of t)for(let h of bits[v])plus[v^h]=h
 function close(a,b,c){
   let V=[a,b,c],S=a|b|c
   for(let i=1;i<V.length;i++)for(let j=0;j<i;j++){
    let v=plus[V[i]|V[j]]
    if(!(S&v)){V.push(v);S|=v}
   }
   if(S!==8191)throw Error("subset")
   return V
 }
 return {plus,close}
}
let reps=[]
outer:for(let r of rows){
 let r0=sig(r),v=r0.close(1,2,8)
 let src=r.map(t=>bits[t].map(u=>v.indexOf(u)))
 for(let q of reps){
  let d=sig(q)
  for(let a of bits[8191])for(let b of bits[8191^a])for(let c of bits[8191^a^b^d.plus[a|b]]){
    let w=d.close(a,b,c)
    if(src.every(([a,b,c])=>d.plus[w[a]|w[b]]===w[c]))continue outer
  }
 }
 reps.push(r)
}

assert.equal(reps.length,2)

// Return the number of forbidden seven-sets. Recheck all conditions
// directly on original labels, without the complement identity.
function forbidden(H,Q){
 assert.equal(Q.length,65)
 let block=q=>Q.filter(v=>!(v&~q))
 for(let t of tr)assert.equal(Q.filter(v=>!(t&~v)).length,H.includes(t)?0:1)
 let n=0
 for(let y of ys){
   let d=block(y)
   assert(d.length>=2)
   if(d.length!==2||pop[d[0]&d[1]]!==2)continue
   let extensions=bits[all^y].filter(t=>block(y|t).length===5)
   if(extensions.length>=2)n++
 }
 return n
}
function test(H){
 let Q=qs.filter(q=>H.every(t=>t&~q))
 let t=tr.filter(t=>!H.includes(t))
 // Each constraint is a disjunction of candidate block indices.
 // Incompatible pairs of blocks are excluded by ban.
 let cond=t.map(v=>Q.map((q,j)=>!(v&~q)?j:-1).filter(j=>j>=0))
 for(let x of xs){
   let h=H.filter(t=>!(t&~x)).length
   if(h>=2)continue
   let L=Q.map((q,i)=>!(q&~x)?i:-1).filter(j=>j>=0)
   if(!h)for(let u of bits[x])cond.push(L.filter(j=>Q[j]&u))
   else cond.push(L)
 }
 let vars=Q.map(q=>[]),act=new Int32Array(Q.length),hit=new Int32Array(cond.length)
 let rem=cond.map(q=>q.length)
 let ban=Q.map(q=>Q.map((p,i)=>pop[p&q]>=3?i:-1).filter(i=>i>=0))
 for(let h=0;h<cond.length;h++)for(let v of cond[h])vars[v].push(h)
 let sel=[],nodes=0,counts=[]
 function block(v,j){
   let f=j>0?!(act[v]++):!(--act[v])
   if(f)for(let w of vars[v])rem[w]-=j
 }
 function find(){
   nodes++
   let idx=-1,best=Infinity
   for(let i=0;i<cond.length;i++)if(!hit[i]&&rem[i]<best){
     best=rem[i]
     idx=i
     if(!best)return
   }
   if(idx<0){
     let f=forbidden(H,sel.map(i=>Q[i]))
     assert(f>0)
     counts.push(f)
     return
   }
   // Branch on the first selected option of this unsatisfied clause.
   let hist=[]
   for(let v of cond[idx])if(!act[v]){
     sel.push(v)
     for(let w of vars[v])hit[w]++
     for(let u of ban[v])block(u,1)
     find()
     for(let u of ban[v])block(u,-1)
     for(let w of vars[v])hit[w]--
     sel.pop()
     block(v,1)
     hist.push(v)
   }
   for(let v of hist)block(v,-1)
 }
 find()
 return {nodes,solutions:counts.length,forbidden:stats(counts)}
}
let totals=reps.map(test)
console.log(totals)
assert.deepEqual(totals.map(t=>t.forbidden),[{40:6,90:2},{}])

