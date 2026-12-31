// Four triangles up to permutations of the rows and labels.
// Each point is represented by its nonzero four-bit column.
import assert from 'node:assert/strict'

const rp=[1,2,4,8];function perms(L){return L.length?L.flatMap(t=>perms(L.filter(v=>t!==v)).map(r=>[t,...r])):[[]]}
let maps=perms(rp).map(P=>Array.from({length:16},(_,s)=>rp.reduce((r,t,j)=>r+((s&t)?P[j]:0),0)))
let family=[]
function rec(A,d,j){
 if(!d.some(Boolean)){
   if(A.length>8)return
   let key=A.join()
   if(maps.some(f=>A.map(v=>f[v]).sort((a,b)=>a-b).join()<key))return
   let T=rp.map(t=>A.reduce((r,a,i)=>(r+((a&t)?1<<i:0)),0))
   if(new Set(T).size<4)return
   let found=T[0]
   for(let i=0;i<4;i++)for(let t of T)if(found&t)found|=t
   if(found!=(1<<A.length)-1)return
   let pop=s=>s.toString(2).split('1').length-1
   let co=T.map(t=>T.filter(v=>pop(t&v)===2).length)
   let kind=co.every(c=>c<=1)?co.reduce((a,b)=>a+b,0)/2:'P'
   // A common edge for three triangles is impossible. Three faces of
   // one tetrahedron complete to the orthocentric case, kept separately.
   let desc=T.map(t=>A.map((_,j)=>t&(1<<j)?j:'').join(''))
   let bad=T.some((u,i)=>T.slice(i+1).some((v,j)=>
     T.slice(i+j+2).some(w=>pop(u&v&w)>=2 || (A.length>4&&pop(u|v|w)===4))))
   family.push({bad,key,kind:A.length===4?'O':kind,n:A.length,desc})
   return
 }
 if(A.length>=8)return
 for(let m=j;m<16;m++){
   let nex=d.map((u,p)=>u-((m>>p)&1))
   if(nex.every(t=>t>=0))rec(A.concat(m),nex,m)
 }
}
rec([],[3,3,3,3],1)

let good=family.filter(q=>!q.bad)
assert.equal(family.length,47)
assert.equal(good.length,37)
let counts=[]
for(let n=4;n<=8;n++){
 let items=good.filter(q=>q.n===n)
 counts.push([0,1,2,'P','O'].map(c=>items.filter(q=>q.kind===c).length))
 for(let {kind,desc} of items)console.log(n,kind,...desc)
}
console.log(counts)

