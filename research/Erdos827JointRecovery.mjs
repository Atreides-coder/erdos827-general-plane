// Integer checks only. No coordinate sampling or arithmetic in positive characteristic.
import assert from 'node:assert/strict'
const C=n=>n*(n-1)/2
function parts(n,k=n) {
  if (!n) return [[]]
  const list=[]
  for(let i=Math.min(k,n);i>=1;i--)
    for(const tail of parts(n-i,i))list.push([i,...tail])
  return list
}
const sum=a=>a.reduce((x,y)=>x+y,0)
const bonus=(c,p)=>{
  const t=Math.min(Math.floor(c/3),c-p)
  const equalNorm=3*t+Math.floor((c-3*t)/2)
  if(p<2)return equalNorm
  const q=Math.min(6,c-p+1)
  return equalNorm+C(p)+C(Math.min(p,q))-Math.max(0,C(c)-C(p)-C(q))
}
const row=c=>Array.from({length:Math.min(c,6)+1},(_,p)=>bonus(c,p))
const cap=c=>Math.max(...row(c))
const blockCap=[0,...Array.from({length:13},(_,i)=>cap(i+1))]
assert.deepEqual(blockCap,[0,0,2,4,8,12,18,16,15,15,14,15,12,12])
const totalCap=n=>Math.max(...parts(n).map(a=>sum(a.map(cap))))
console.log('center caps',blockCap.join(' '))
console.log('partition caps',blockCap.map((_,i)=>totalCap(i)).join(' '))
let best=-1,worst=[]
for(const part of parts(12)){
  // If six labels with one center lie on a six-point line, the six cross
  // stars each lose one. If there are two such blocks all 36 pairs lose one.
  const k=part.filter(t=>t===6).length
  for(let j=0;j<=k;j++){
    const s=sum(part.filter(t=>t!==6).map(cap))+j*bonus(6,6)
      +(k-j)*Math.max(...row(6).slice(0,6))-[0,6,36][j]
    if(s>best){best=s;worst=[]}
    if(s===best)worst.push([part,j])
  }
}
console.log('12 all bounded: extra',best,'at',JSON.stringify(worst))
assert(best<30)
for(const n of [12,13]){
  let cases=0
  for(let a=0;2*a<=n-1;a++)for(let b=0;2*a+3*b<=n-1;b++)
    for(let d=0;2*a+3*b+4*d<=n-1;d++){
      let q=a+2*b+3*d,m=b+2*d
      const count=C(q)-m-d
      if(n===12)assert(11*count<=24*q+10*m)
      else assert(2*count<=5*q+2*m)
      cases++
    }
  const M=Math.floor(n*Math.floor((n-1)/2)/2)
  const need=(n===12?792:1287)-(n-4)*M
  const Q=n===12?Math.ceil((11*need-20*M)/24):Math.ceil((2*need-4*M)/5)
  assert.equal(Q,n===12?228:344)
  const upper=3*C(n)+(n===12?best:totalCap(n))
  assert(upper<Q)
  const g=n===12?25:27
  let checks=[]
  for(let r=1;r<=n;r++){
    const s=n-r
    const needCross=Q-3*C(s)-totalCap(s)
    const lower=Math.max(Math.ceil(needCross/(2*r)),Math.ceil((Q-s*g)/r))
    checks.push(lower)
  }
  console.log({n,cases,M,need,Q,upper,checks})
  assert(Math.min(...checks)>=(n===12?14:26))
}
// Bound with r individually recoverable points in 13. Nonrecoverable
// vertices each allow at most five partners on any fixed old endpoint.
function U(r){
  const s=13-r
  return 3*C(s)+totalCap(s)+5*s*r+11*C(r)
}
assert.deepEqual([0,1,2,3].map(U),[270,294,316,344])
const top=parts(10).filter(a=>sum(a.map(cap))===26)
assert.deepEqual(top,[[6,4]])
assert.equal(row(6).indexOf(18),6)
console.log('13, r=0..3',[0,1,2,3].map(U),'only equality sizes',top)
// In 13 points one six-point line and two five-point lines may meet in
// three different points. The second and third have no positive bonus.
let extra=0
for(let c=1;c<=13;c++)for(let p=Math.max(2,c-7);p<=Math.min(6,c);p++){
  const t=Math.min(c-p,Math.floor(c/3)),e=3*t+Math.floor((c-3*t)/2)
  for(let i=0;i<=5;i++)for(let j=0;j<=5;j++){
    if(i+j>c-p+3||Math.max(i,j)>c-p+1)continue
    const up=C(p)-Math.max(0,C(c)-C(p)-C(i)-C(j))+e
    assert(up<=blockCap[c])
    if(c===6&&up===18)assert.equal(p,6)
    extra++
  }
}
console.log('13, extra line occupancy bounds checked',extra)
