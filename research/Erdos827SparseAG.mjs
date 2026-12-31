// Classify 13-point 3-packings for which every 7-set contains
// at least two blocks and any 7-set with exactly two has intersection 1.
import assert from 'node:assert/strict'
const all=8191, W=31
const B=Array.from({length:all+1},(_,m)=>{
  let a=[]
  while(m){let t=m&-m;a.push(t);m^=t}
  return a
})
const pop=B.map(a=>a.length), masks=B.map((_,q)=>q)
const sets=k=>masks.filter(m=>pop[m]===k)
const old=B[W], pairs=sets(2).filter(m=>m<=W), Q4=sets(4), Q5=sets(5)
function perm(a){
  if(!a.length)return [[]]
  return a.flatMap(x=>perm(a.filter(y=>y!==x)).map(r=>[x,...r]))
}
const maps=perm(old).map(p=>Array.from({length:32},(_,s)=>p.reduce((n,t,j)=>n+((s>>j)&1?t:0),0)))
let match=[[]]
for(let a of pairs){
 match.push([a])
 for(let b of pairs)if(b>a&&!(a&b))match.push([a,b])
}
function verify(A){
  if(A.length<2)return false
  return A.length!==2||pop[A[0]&A[1]]===1
}

function solve(T,full){
 assert.equal(T.length,8)
 let n=T.length,pts=T.map((_,i)=>32<<i),M=T.map((L,i)=>L.map(u=>u|pts[i]))
 // avail[i] lists old pair slots still free at the external point i.
 let avail=T.map(L=>pairs.reduce((mask,e,i)=>L.some(t=>!(e&~t))?mask:mask|(1<<i),0))
 let E=T.map(()=>[]),built=T.map(()=>[]),order=[],nodes=0,solutions=[]
 for(let i=1;i<n;i++)for(let j=0;j<i;j++){
  let choices=[]
  for(let A of match){
   let mask=A.reduce((m,e)=>m|(1<<pairs.indexOf(e)),0)
   if(mask&~(avail[i]&avail[j]))continue
   let extra=A.map(e=>e|pts[i]|pts[j])
   if(!verify([...M[i],...M[j],...extra]))continue
   choices.push({mask,A,extra,U:A.reduce((x,y)=>x|y,0)})
  }
  E[i][j]=choices
  order.push([i,j])
 }
 // If all pairs are full, t marked old triples through e imply
 // 3-t holes within W, hence t-2 external holes through e.
 let req=pairs.map(e=>T.filter(L=>L.some(t=>!(e&~t))).length-2)
 let stack=[],zero=T.map(L=>L.length?0:W)
 function valid3(i,j,k){
  let A=built[i][j],D=built[i][k],H=built[j][k]
  let oldLabels=31^(A.U|D.U|H.U)
  let labels=[...M[i],...M[j],...M[k],...A.extra,...D.extra,...H.extra]
  let extra=pts[i]|pts[j]|pts[k]
  let valid=0
  if(labels.length<4)return 0
  for(let t of [0,...B[oldLabels]]){
   let L=t?labels.concat([t|extra]):labels
   if(L.length<5)continue
   if(old.some(u=>!verify(L.filter(m=>!(m&u)))))continue
   if(!t)return 32 // No third-layer block required.
   valid|=t
  }
  return valid
 }
 function ok3(i,j,k,g){
   if(!g)return false
   if(g==32)return true
   let p=pts[i]|pts[j]|pts[k],ban=0
   for(let [q,h] of stack)if(pop[p&q]==2&&pop[h]==1)ban|=h
   if(!(g&~ban))return false
   stack.push([p,g&~ban]);return true
 }
 function rec(d){
   nodes++
   if(d===order.length){
     solutions.push([...M.flat(),...order.flatMap(([i,j])=>built[i][j].extra)])
     return
   }
   let [i,j]=order[d]
   for(let X of E[i][j]){
    if(X.mask&~(avail[i]&avail[j]))continue
    built[i][j]=built[j][i]=X
    let len=stack.length,v=true
    for(let k=0;k<j;k++){
      if(!ok3(i,j,k,valid3(i,j,k))){v=false;break}
    }
    // Removing old u leaves no mark iff u is in all listed sets.
    let u0=W
    for(let a of [...T[i],...T[j],...X.A])u0&=a
    if(u0&(zero[i]|zero[j]))v=false
    if(v){
     zero[i]|=u0;zero[j]|=u0
     avail[i]^=X.mask;avail[j]^=X.mask
     let bad=false
     if(full&&j===i-1)for(let h=0;h<10;h++){
       let tot=0
       for(let l=0;l<n;l++)if((avail[l]>>h)&1)tot+=l<=i?1:-1
       if(tot>req[h]){bad=true;break}
     }
     if(!bad)rec(d+1)
     avail[i]^=X.mask;avail[j]^=X.mask
     zero[i]^=u0;zero[j]^=u0
    }
    stack.length=len
   }
 }
 rec(0)
 return {nodes,solutions}
}
// M records holes via complement pairs within W. H represents
// the two triples at the same external point when d=1.
function cases(h,d){
 let out=[]
 function rec(M,E){
  if(M.length<h){for(let m of E)rec(M.concat(m),E.filter(v=>v>m));return}
  let used=pairs.filter(e=>!M.includes(e))
  let x=d?match.filter(k=>k.length==2&&k.every(e=>used.includes(e))):[[]]
  for(let H of x){
   let key=[...M,...H].join()
   if(maps.some(f=>[...M.map(e=>f[e]).sort((a,b)=>a-b),...H.map(e=>f[e]).sort((a,b)=>a-b)].join()<key))continue
   let T=(h+d>2?[[]]:[]).concat(d?[H.map(v=>31^v)]:[],used.filter(e=>!H.includes(e)).map(v=>[31^v]))
   out.push({M,H,T})
  }
 }
 rec([],pairs)
 return out
}

let first=[]
for(let [h,d] of [[2,0],[2,1],[3,0]])for(let z of cases(h,d)){
  if(h===2&&(z.M[0]&z.M[1]))continue
  let {nodes,solutions}=solve(z.T,h===2)
  console.log('holes, double, nodes, survivors',z.M,z.H,nodes,solutions.length)
  if(h===2)assert.equal(solutions.length,0)
  else first.push(...solutions)
}
assert.equal(first.length,8)

// Each projection stores all blocks with at least two labels of its base.
// Once that base has three holes, its eight remaining labels are forced
// by the seven triple extensions, after a permutation of the base.
function extend(basis){
 const yes=new Set(basis),projections=new Set([W])
 function visible(a){
   for(let y of projections)if(pop[a&y]>=2)return true
   return false
 }
 while(true){
   let size=projections.size
   for(let q of Q5){
     if(projections.has(q)||!B[q].every(t=>visible(q^t)&&!yes.has(q^t)))continue
     let extmask=new Map()
     let complete=true
     for(let u of B[q])for(let v of B[q])if(v<u){
       let a=q^u^v
       for(let m of yes)if(!(a&~m)){
         assert(!extmask.has(a))
         extmask.set(a,m^a)
       }
       if(!extmask.has(a)&&!visible(a))complete=false
     }
     if(!complete||extmask.size!==7)continue
     let compatible=new Map()
     for(let other of first)for(let f of maps){
       let pmap=old.map(e=>B[q][old.indexOf(f[e])])
       function lift(s){
         let a=0
         while(s){let t=s&-s;a|=pmap[31-Math.clz32(t)];s^=t}
         return a
       }
       let ok=true
       for(let m of other)if(pop[m&W]===3){
         let y=extmask.get(lift(m&W))
         if(!y){ok=false;break}
         pmap[31-Math.clz32(m&~W)]=y
       }
       if(!ok)continue
       let left=all^pmap.reduce((r,a)=>r|a,0)
       if(pop[left]!==1)continue
       pmap[5]=left
       let known=other.map(lift).sort((a,b)=>a-b)
       if(known.some(l=>visible(l)&&!yes.has(l)))continue
       if([...yes].some(m=>pop[m&q]>=2&&!known.includes(m)))continue
       compatible.set(known.join(),known)
     }
     if(!compatible.size)return null
     if(compatible.size===1){
       projections.add(q)
       for(let l of compatible.values().next().value)yes.add(l)
     }
   }
   if(size===projections.size)break
 }
 // Every undecided block would violate triple packing.
 const marks=[...yes]
 assert(Q4.every(q=>visible(q)||marks.some(m=>pop[m&q]===3)))
 return marks
}
function check(marks){
  assert.equal(marks.length,55)
  assert(marks.every(a=>marks.every(b=>pop[a&b]!==3)))
  let counts={}
  for(let q of sets(7)){
    let rows=marks.filter(m=>!(m&~q))
    assert(verify(rows))
    counts[rows.length]=(counts[rows.length]||0)+1
  }
  assert.deepEqual(counts,{2:672,3:1008,7:36})
  // Find four binary coordinates vanishing at point 0 (mask bit 1).
  let basis=[],space=[0]
  for(let m of masks)if(!(m&1)&&marks.every(q=>pop[m&q]%2===0)&&!space.includes(m)){
    space.push(...space.map(a=>a^m))
    basis.push(m)
  }
  assert.equal(basis.length,4)
  const at=u=>basis.reduce((a,m,j)=>a+((u&m)?1<<j:0),0)
  let coords=B[all].map(at)
  assert.equal(new Set(coords).size,13)
  for(let q of Q4)assert.equal(marks.includes(q),B[q].reduce((r,u)=>r^at(u),0)===0)
  return coords
}
let count=0
for(let [i,b] of first.entries()){
  let marks=extend(b)
  if(marks)count++
  console.log('template',i+1,marks?check(marks).join(' '):'inconsistent')
}
assert.equal(count,4)

