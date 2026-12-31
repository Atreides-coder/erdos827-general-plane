// Independent checks. Generate two-colorings on POSITION blocks instead of
// iterating deletion sets, and maximize by a recursive search with free pairs.
import assert from 'node:assert/strict'
const bits=x=>x?1+bits(x&(x-1)):0
for(const [pattern,expected] of Object.entries({'22':27,'211':27,'1111':22,'221':20,'2111':20,'11111':18})){
  const blocks=[...pattern].map(Number)
  const n=blocks.length,l=blocks.reduce((a,b)=>a+b,0)
  const rows=[]
  for(let omit=-1;omit<n;omit++){
    const ops=new Map([[0,0]])
    for(let col=0;col<3**n;col++){
      // 0 = unavailable, 1/2 = either of the two circles
      let x=col,removed=0,c=[1]
      for(let j=0;j<n;j++){
        const z=x%3;x=Math.floor(x/3)
        const size=blocks[j]-Number(j===omit)
        if(!size&&z){removed=3;break}
        if(z===0)removed+=size
        c.push(z)
      }
      if(removed>2)continue
      let mask=0
      for(let j=1;j<=n;j++)for(let i=0;i<j;i++)
        if(c[j]&&c[j]===c[i])mask |= 1<<((j*(j-1))/2+i)
      ops.set(mask,Math.max(ops.get(mask)||0,[5,2,1][removed]))
    }
    const filtered=[...ops].filter(([m,w])=>![...ops].some(([b,t])=>b!==m&&(b&m)===b&&t>=w))
    for(let j=0;j<(omit<0?11-l:blocks[omit]);j++)rows.push(filtered)
  }
  const memo=rows.map(()=>new Map())
  function rec(i,available){
    if(i===11)return 0
    if(memo[i].has(available))return memo[i].get(available)
    let mx=0
    for(const [m,w] of rows[i])if((m&available)===m)mx=Math.max(mx,w+rec(i+1,available^m))
    memo[i].set(available,mx)
    return mx
  }
  assert.equal(rec(0,(1<<(n*(n+1)/2))-1),expected)
  console.log(pattern,expected)
}
// A fixed deletion partition of type 221 also covers any refinement.
// Test all six mirror projections directly, without merging equivalence classes.
const tests=[3,5,9,17,6,10,18,12,20,24].filter(x=>x!==3&&x!==12)
const opt=[]
for(let i=0;i<=5;i++)for(let j=i===5?5:i+1;j<=5;j++)for(let k=0;k<=5;k++){
  if(k<5&&(k===i||k===j))continue
  const b=((1<<i)|(1<<j))&31,s=(b|(1<<k))&31
  opt.push({b,s,need:tests.reduce((t,p,h)=>t|((p&s)?0:1<<h),0)})
}
let best=0
function go(start,saved,base,prior){
  if(prior.length>best)best=prior.length
  assert(prior.length<=5)
  for(let j=start;j<opt.length;j++){
    const t=opt[j]
    if(saved&t.need)continue
    if((t.b&base)&&prior.some(u=> (t.b&u.b)&&(bits(t.b)!==2||bits(u.b)!==2||bits(t.s)!==3||bits(u.s)!==3||(t.s|u.s)!==31)))continue
    go(j,saved|t.need,base|t.b,[...prior,t])
  }
}
go(0,0,0,[])
console.log('mirror maximum',best)
// Maximize the bonus for a given upper bound on a six-point occupancy
// by integer convolution, then allow every possible count of cross pairs.
const C=n=>n*(n-1)/2
let max=0
for(let P=0;P<=6;P++){
 const bonus=[0]
 for(let a=1;a<=13;a++){
   let T=0
   for(let c=1;c<=a;c++)for(let p=0;p<=Math.min(c,P);p++){
     let u=0
     for(let h=0;h<=c-p&&3*h<=c;h++)u=Math.max(u,3*h+Math.floor((c-3*h)/2))
     let v=0
     for(let j=0;j<=p&&p+j<=c+1;j++)v=Math.max(v,C(p)+C(j))
     T=Math.max(T,bonus[a-c]+u+v)
   }
   bonus.push(T)
 }
 for(let a=P;a<=13;a++){
   const b=13-a
   for(let cross=0;cross<=a*b;cross++){
     if(cross>a*b-Math.max(0,P-1)*Math.max(0,b-6+P))continue
     for(let within=0;within<=C(b)&&cross+2*within<=5*b;within++){
       let tenQ=3120-10*C(a)+10*bonus[a]+10*cross+14*within+18*a
       const total=tenQ+44*Math.floor((6*a+5*b)/2)
       max=Math.max(max,total)
       assert(total<5148)
     }
   }
 }
}
console.log('relaxed total upper bound',max/4)
// Without floor/ceiling improvements in the partner count.
for(const [d,m,c,goal] of [[3,13,114,8508],[4,9,108,8652]]){
  // The upper bound increases in t and L with L<=12-t.
  const t=d+1, L=12-t
  const bound=24*(198+7*C(t)-(3*(12-t)+4*L)/2)+c*(t*m+L)/2
  assert.equal(bound,goal)
  assert(bound<8712)
  console.log('unrounded twelve-point upper',d,bound)
}
// Ten vertices at a pivot. DP by components, using ONLY pairs of
// edges that induce a matching. Work with six times the excess W-2q.
const cap=[0,0,0,0,0],num=cap.slice()
function paths(n,k,q,m,blocked,t){
 if(t>4)return
 const excess=3*(q*q-blocked-4*q)
 for(let d=t;d<=4;d++){
   num[d]++
   assert(excess<=(d<=2?3:5)*m)
   if(m>0)cap[d]=Math.max(cap[d],Math.ceil(excess/m))
 }
 for(let code=k;code<=2*n+1;code++){
   if(code===5)continue
   const v=code>>1, ring=code%2,e=v-1+ring
   // Each edge blocks itself and edges within graph distance two.
   const block=ring?e*Math.min(e,5):e+2*Math.max(0,e-1)+2*Math.max(0,e-2)
   paths(n-v,code,q+e,m+e-1+ring,blocked+block,
         t+(ring?v:Math.max(0,v-4)))
 }
}
paths(10,4,0,0,0,0)
console.log('ten vertex graphs, counts and ceil(6*(W-2q)/m)',num,cap)
for(let d=0;d<=4;d++){
  let best=0
  for(let t=0;t<=d;t++){
    if(d<=2){
      const M=11-t+6*C(t)
      const Q=3*C(10)+6*C(t)+10
      best=Math.max(best,2*Q+8*M)
    } else {
      const M=Math.floor(((d===3?13:9)*t+11-t)/2)
      for(let b=0;b<=4;b++)for(let s=0;s<=10;s+=2)
        best=Math.max(best,M+6*b+90+b+4*s+M-b)
    }
  }
  assert(best<(d<=2?462:210))
  console.log('ten anchor contradiction, d, bound, required',d,best,d<=2?462:210)
}
// After erasing x,z: strengthen the observer bound for d=4.
// Four interior vertices, six exterior. Three disjoint restrictions on
// the interior graph: <=4 edges, degree <=1 at cross endpoints, <=6-j.
let cap4=0
for(let j=0;j<=4;j++){
 let top=0
 for(let g=0;g<64;g++){
   const deg=[0,0,0,0]
   for(let i=0,n=0;i<4;i++)for(let k=i+1;k<4;k++,n++)if(g>>n&1){deg[i]++;deg[k]++}
   if(bits(g)>4||bits(g)+j>6||deg.slice(0,j).some(k=>k>1))continue
   top=Math.max(top,bits(g)+j+Math.floor((6-j)/2))
 }
 cap4=Math.max(cap4,top)
 console.log('cross edges, observer upper',j,top)
}
assert.equal(cap4,7)
for(let d=0;d<=4;d++){
 let best=0
 for(let t=0;t<[2,2,3,3,4][d];t++)for(let l=0;l<=11-t;l++){
    const Q=3*C(11)+6*C(t)-2*l
    const M=d<=2 ? l+6*C(t) : Math.floor(((d===3?13:cap4)*t+l)/2)
    const bound=6*Q+(t<=2?24:26)*M
    assert(bound<3*462)
    best=Math.max(best,bound)
 }
 console.log('binary count contradiction d, upper times 3',d,best,'< 1386')
}
// Nine vertices. With <=1 forced vertex there is no cycle and at most
// one path on five vertices. Other nontrivial paths have order 2,3,4.
{
 let checked=0,hi=0
 for(let a=0;a<=4;a++)for(let b=0;b<=3;b++)for(let c=0;c<=2;c++)for(let e=0;e<=1;e++){
   if(2*a+3*b+4*c+5*e>9) continue
   const q=a+2*b+3*c+4*e, m=b+2*c+3*e
   const w=C(q)-m-c-2*e
   assert(2*w<=3*(q+m))
   checked++
 }
 for(let t=0;t<=1;t++)for(let L=0;L<=10-t;L++){
    const q=Math.floor((270-3*(10-t)-4*L)/2)
    hi=Math.max(hi,3*q+18*L)
 }
 assert.equal(checked,23)
 assert.equal(hi,480)
 console.log('nine vertex path counts, twice maximum',checked,hi,'< 504')
}
for(const n of [7,8]){
 let count=0
 for(let a=0;a<=4;a++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++)for(let e=0;e<=n-7;e++){
   if(2*a+3*b+4*c+5*e>n) continue
   const q=a+2*b+3*c+4*e, m=b+2*c+3*e
   const w=C(q)-m-c-2*e
   assert(n===7?w<=q+m:4*w<=6*q+m)
   count++
 }
 console.log('small pivot graph vertices and count',n,count)
}
const steps=[8,8,4,4,2,2,1,1]
let windows=1,rows=1
for(let j=0;j<steps.length;j++){
  const m=5+j
  windows+=C(m)*C(m-2)/6
  rows*=steps[j]
}
assert.equal(windows,1287)
assert.equal(rows,4096)
console.log('full chain window count and conditional row cap',windows,rows)
