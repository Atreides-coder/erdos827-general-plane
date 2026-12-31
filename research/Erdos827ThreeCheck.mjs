// Join three projections with independent reduction choices and a common equality table.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const pc=x=>x.toString(2).replaceAll('0','').length;
const mask=[...Array(128).keys()];
const triples=mask.filter(m=>pc(m)===3);
const perms=a=>a.length?a.flatMap(x=>perms(a.filter(t=>t!==x)).map(v=>[x,...v])):[[]];
const action=perm=>mask.map(x=>perm.reduce((r,v,i)=>x>>i&1?r|1<<v:r,0));
const perm4=perms([0,1,2,3]);
const cmp=([x,y])=>128*Math.min(x,y)+Math.max(x,y);
const tag=e=>e.map(cmp).sort((a,b)=>a-b).join(',');
const act=(e,p)=>e.map(([a,b])=>[p[a],p[b]]);
function accept(edges){
 let c=[...mask],row=new Set();
 for(let [a,b] of edges)if(c[a]!==c[b]){
    let u=c[a],v=c[b];for(let t of triples)if(c[t]===u)c[t]=v;
 }
 for(let a of triples)for(let b of triples)if(a<b&&c[a]===c[b]){
   let support=a|b;
   for(let w=support;w<128;w=(w+1)|support)if(pc(w)===5){
     if(row.has(w))return false;
     row.add(w);
   }
 }
 return true;
}
const groups=new Map();
for(let name of ['Pos','Neg']){
 let data=fs.readFileSync((process.argv[2]||'Erdos827Three')+name+'.txt','utf8').trim().split('\n');
 assert.equal(data.length,name==='Pos'?(process.argv[2]?112:110):108);
 for(let line of data){
   let [root,...a]=line.split(' '),[q,b,...x]=a.map(Number);
   let edges=[];for(let j=0;j<x.length;j+=2)edges.push([x[j],x[j+1]]);
   assert.equal(x[0],25);assert.equal(x[1],7);assert.equal(x[2],q+32);assert.equal(x[3],b);
   assert(b!==7&&pc(q|b)===4&&pc(b)===3);
   const key=name+root;
   if(!groups.has(key))groups.set(key,new Map());
   groups.get(key).set(tag(edges),{edges,b});
 }
}
// Repeat a local test in all labellings. A and B are the two outer pairs at the center.
const star=new Map();
let raw=0,passed=0;
for(let v of groups.values())for(let a of v.values())for(let b of v.values())if(a.b<b.b){
  raw++;
  const edges=[...a.edges,...act(b.edges,action([0,1,2,3,4,6,5]))];
  if(!accept(edges))continue;
  passed++;
  for(let p of perm4)for(let rev of [false,true]){
    let w=act(edges,action([...p,4,...(rev?[6,5]:[5,6])]));
    let A=w.filter(([a,b])=>!((a|b)&64)),B=w.filter(([a,b])=>!((a|b)&32));
    const dedup=L=>[...new Map(L.map(e=>[cmp(e),e])).values()];
    A=dedup(A);B=dedup(B);
    if(!star.has(tag(A)))star.set(tag(A),new Map());
    star.get(tag(A)).set(tag(B),[A,B]);
  }
}
console.log('projection groups',groups.size,'local pairs',raw,'consistent',passed,'ordered stars',[...star.values()].reduce((s,a)=>s+a.size,0));
let pairs=0,three=0,open=0;
// Move Y or Z into the first slot. In both cases X must move into slot 5.
const swapXY=action([0,1,2,3,5,4,6]),swapXZ=action([0,1,2,3,5,6,4]);
let cap=0;
for(let v of star.values())for(let [XY,XZ] of v.values()){
  if(!XY.some(([a,b])=>a===25&&b===7))continue;
  cap++;
  let left=star.get(tag(act(XY,swapXY)));
  let right=star.get(tag(act(XZ,swapXZ)));
  if(!left||!right)continue;
  pairs++;
  for(let [,h] of left.values()){
     const YZ=act(h,swapXY);
     if(!right.has(tag(act(YZ,swapXZ))))continue;
     three++;
     if(accept([...XY,...XZ,...YZ]))open++;
  }
}
console.log('normalized',cap,'both reversals',pairs,'three reversals',three,'open',open);
assert.equal(cap,404);assert.equal(pairs,208);assert.equal(three,0);assert.equal(open,0);
