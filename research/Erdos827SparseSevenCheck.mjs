// Necessary support tests for a selected single-mark seven-set with two leave triples.
// No assignments of the mixed triangle equalities are made here.

import fs from 'node:fs';
const pc=n=>n.toString(2).replaceAll('0','').length;
let tables=[],t;
for(let l of fs.readFileSync('Erdos827OneMarkedSeven.txt','utf8').trim().split('\n')){
 let [z,...a]=l.split(' '),b=a.map(Number);
 if(z=='R')tables.push(t=[]);if(z=='L')t.push(b)
}
const V=Array.from({length:128},(_,i)=>i),sub=(a,b)=>(a&b)===a;
const W=V.filter(x=>pc(x)==5&&(15&x)!=15);
let total=0,used=0,shared=0;
const pp=V.filter(x=>pc(x)==2),perms=L=>L.length?L.flatMap(i=>perms(L.filter(j=>j!==i)).map(r=>[i,...r])):[[]];
const p4=perms([0,1,2,3]);
function shape(m){
 let a=m.map(i=>1),tags=[];
 for(let t=1;t<512;t*=2){
    let v=0;for(let i=0;i<4;i++)if(t&m[i])v|=1<<i;
    if(v)tags.push(v);
 }
 return p4.map(P=>tags.map(e=>P.reduce((x,j,k)=>x+((e>>j&1)<<k),0)).sort((a,b)=>a-b).join('.')).sort()[0];
}
let shapes=new Set([[15,51,60,197],[15,51,85,172],[15,51,92,180]].map(shape));
let cache=new Map();
const tests=V.filter(x=>pc(x)==6).map(x=>x|384);
function valid(q){
 for(let f of W)if(!q.some(v=>sub(v,f|384)))return false;
 for(let m of tests){
   let a=q.filter(v=>sub(v,m));if(a.length<4)return false;
   if(a.length===4&&!shapes.has(shape(a)))return false;
 }
 return true
}
function merge(x,y){
 let a=x.join('.'),b=y.join('.'),key=a<b?a+'_'+b:b+'_'+a;
 if(cache.has(key))return cache.get(key);
 const q=[15,...x.map(t=>t+128),...y.map(t=>t+256)];
 let allowed=pp.filter(e=>![...x,...y].some(v=>sub(e,v)));
 let out=[];
 function visit(h,used,p){
    if(valid([...q,...p.map(i=>pp[i]|384)]))out.push(p);
    for(let j=h;j<allowed.length;j++)if(!(allowed[j]&used))visit(j+1,used|allowed[j],[...p,pp.indexOf(allowed[j])]);
 }
 visit(0,0,[]);cache.set(key,out);return out
}
let n1=0,n2=0;
function all(p,miss){
 const left=pp.map(e=>Number(sub(e,15))+miss.filter(m=>sub(e,m)).length);
 let E=[];
 for(let i=0;i<6;i++)for(let j=0;j<i;j++){
    let opts=merge(p[i],p[j]).filter(v=>v.every(t=>left[t]));
    if(!opts.length)return false;
    if(!opts[0].length)continue;
    E.push([1<<i|1<<j,opts])
 }
 n1++;
 E.sort((a,b)=>a[1].length-b[1].length);
 const masks=pp.map(()=>0);
 function search(i){
   if(i===E.length)return true;
   let [b,vs]=E[i];
   for(let v of vs)if(v.every(k=>left[k]&&!(b&masks[k]))){
      for(let k of v){left[k]--;masks[k]|=b}
      if(search(i+1))return true;
      for(let k of v){left[k]++;masks[k]^=b}
   }
   return false;
 }
 return search(0);
}
for(let [i,s] of tables.entries()){
 let n=0,q=0,v=0,h=0;
 function rec(list,p,cur){
    if(p.length==6){
       n++;
       if(cur.size>29)return;q++;
       const miss=V.filter(j=>pc(j)==3&&j>15&&!cur.has(j));
       if(!W.some(w=>miss.filter(t=>sub(t,w)).length>=2))return;
       v++;if(all(p,miss)){h++;n2++}
       return
    }
    for(let j=0;j<=list.length+p.length-6;j++){
        let z=list[j];rec(list.slice(j+1).filter(a=>!a.some(t=>z.includes(t))),p.concat([z]),new Set([...cur,...z]))
    }
 }
 rec(s,[],new Set());
 console.log(i,n,q,v,h,cache.size);total+=n;used+=q;shared+=v;
}
console.log(total,used,shared,n1,n2)
if([total,used,shared,n1,n2].join()!=='30409,28216,27938,27034,26464')throw Error('unexpected count');
