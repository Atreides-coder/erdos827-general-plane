// Tests for changing the base of an ordered six-point system.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const read=f=>fs.readFileSync(f,'utf8').trim().split('\n').filter(Boolean).map(r=>r.trim().split(/\s+/).map(Number));
const B=[1,2,4,8,16,32],bits=k=>B.filter(x=>x&k),pop=k=>bits(k).length;
const triples=Array.from({length:64},(_,i)=>i).filter(k=>pop(k)==3);
const pairs=[...new Set(B.flatMap(i=>B.filter(j=>j>i).map(j=>i+j)))];
const perms=L=>L.length?L.flatMap(i=>perms(L.filter(j=>j!==i)).map(r=>[i,...r])):[[]];
const permutations=perms(B).map(S=>Array.from({length:64},(_,i)=>B.reduce((s,b,j)=>i&b?s+S[j]:s,0)));
function parse(r){
 let [m,id,...a]=r,G={},mark=0;
 for(let k=0;k<a.length;k+=2){
    let u=a[k],v=a[k+1],Q=u|v;
    if(pop(Q)==4)mark=Q;
    for(let i of bits(63-Q)){assert(!G[i]);G[i]=[u,v];}
 }
 assert(B.every(i=>G[i]));
 return {G,mark,m,id}
}
const tag=(g,P)=>B.map(i=>g[i].map(x=>P[x]).sort((a,b)=>a-b).join(',')).sort().join('/');
const idperm=Array.from({length:64},(_,j)=>j);
const cases=new Map();
for(let k=0;k<2;k++){
   let data=read('Erdos827Six'+(k?'Mirror':'Pairs')+'.txt');
   if(!k) for(let r of data){
     if(!cases.has(r[1]))cases.set(r[1],{...parse(r),possible:new Set()});
   }
   const idx=new Set(read(process.argv[2+k]||'Erdos827Six'+(k?'Mirror':'')+'Remaining.txt').map(a=>a[0]));
   console.log(k?'mirror':'ordinary',idx.size);
   for(let l of idx){
     let a=parse(data[l-1]);
     let c=cases.get(a.id),t=tag(c.G,idperm),cnt=0;
     for(let P of permutations)if(tag(a.G,P)==t){
         c.possible.add(P[48]);cnt++;
     }
     assert(cnt>0);
   }
}
function check({G,mark,m,id,possible}){
 let D=mark?63^mark:0, A=63-D;
 const Fallowed=p=>{
   if(p==D)return false;
   if(possible.has(p))return true;
   for(let i of bits(p)){
      let [u,v]=G[i],j=p^i;
      if(!((u^v)&j))return true;
   }
   return false;
 }
 let free=pairs.filter(Fallowed);
 let success=0;
 let example;
 for(let mask=0;mask<2**free.length;mask++){
   let F=new Set(free.filter((s,i)=>mask&(1<<i)));
   let E=e=>e!==D&&!F.has(e);
   let choices=triples.filter(t=>bits(63-t).every(i=>!F.has(63^t^i)));
   let lows=[[],...choices.map(t=>[t])];
   for(let u of choices)for(let v of choices)if(u<v&&(!(u&v)||(u|v)==mark))lows.push([u,v]);
   for(let L of lows){
      if(!legal(F,E,L))continue;
      success++;example??=[...F].map(x=>bits(x).map(Math.log2).join('')).join(' ')+':'+L;
   }
 }
 if(success)console.log(id,possible.size,free.length,success,example||'');
 return success;
 function legal(F,E,L){
   // Three rank-three good extensions of a rank-two triple must give a ring.
   for(let t of triples)if(!L.includes(t)&&bits(63^t).every(i=>E(63^t^i))){
     let edges=bits(63^t).flatMap(i=>G[i]);
     if(new Set(edges).size!==3||edges.some(e=>edges.filter(f=>e===f).length!==2))return false;
   }
   for(let t of L){
      let unique=0;
      for(let i of bits(63^t))if(!(i&D))for(let x of bits(t))if(E(i+x)){
         let j=63^t^i;
         if(bits(j).some(k=>(k|t)==mark))continue;
         if(!G[i].includes(t))return false;
         unique|=x;
      }
      if(pop(unique)>1)return false;
   }
   if(L.some(t=>(t&mark)==t)){
      // A contains a rank-one triangle, hence rank 2. The two extra points move freely over A.
      for(let i of bits(mark))for(let j of bits(D))if(F.has(i+j)==L.includes(mark^i))return false;
   }
   for(let e of pairs)if(E(e)){
      let W=63-e;
      let circle={},other=new Set();
      for(let i of bits(e)){
         let j=e^i;
         let [u,v]=G[i];
         for(let x of bits(W)){
            if(!E(i+x)||L.includes(W^x))continue;
            let touch;
            if(i&D){
               if(Boolean(j&u&v)!=Boolean(x&u&v))return false;
               if(j&u&v){other.add(x);continue;}
               touch=u&v;
            }else{
               if((x|j)&u&v)return false;
               touch=(x&u?u:v)&(W^x);
            }
            if(x in circle&&circle[x]!==touch)return false;
            circle[x]=touch;
         }
      }
      for(let x of bits(W))if(x in circle){
          if(other.has(x))return false;
          for(let y of bits(W^x))if(y in circle && Boolean(circle[x]&y)!=Boolean(circle[y]&x))return false;
      }
   }
   return true;
 }
}
let n=0;
assert.equal(cases.size,2495);
console.log('orbits',cases.size,'with unresolved seeds',[...cases.values()].filter(x=>x.possible.size).length);
for(let c of cases.values())if(check(c))n++;
console.log('open',n);
assert.equal(n,0);
