// Generate the compatibility relaxation for twelve old points.
// Run with --list for all partitions, or pass one listed partition.
// Standard output is DIMACS. No floating point geometry or coordinate sampling.
import assert from 'node:assert/strict';
function partitions(n,top) {
 if (n===0) return [''];
 const out=[];
 for(let a=Math.min(n,top);a>=1;a--) {
  for(const tail of partitions(n-a,a)) if(tail.length<5)out.push(a+tail);
 }
 return out;
}
const cases=partitions(12,4);
assert.equal(cases.length,11);
if(process.argv[2]=='--list'){console.log(cases.join(' '));process.exit(0);}

const groups=process.argv[2];
assert(cases.includes(groups));
const project = !groups.includes('2');
let g=[],s=[];
for(let [i,h] of [...groups].entries()){
 for(let j=0;j<+h;j++){
  g.push(i);
  s.push(h==2?2:j<2?1:0);
 }
}
const V=g.map((_,i)=>i);
const subsets=(U,k)=>k==0?[[]]:U.flatMap((a,i)=>subsets(U.slice(i+1),k-1).map(v=>[a,...v]));
let E=[],vNames=[false],clauses=[];
const fresh=x=>vNames.push(x)-1;
const c=(...lits)=>clauses.push(lits);
const amo=v=>{for (let [a,b] of subsets(v,2))c(-a,-b)};
for(let [a,b] of subsets(V,2)){
 if(g[a]!=g[b])continue;
 for(let mode of ['C','H']){
  if(mode=='C'&&s[a]!=s[b]||mode=='H'&&s[a]==s[b]&&s[a]!=2)continue;
  let m=V.map(k=>k==a||k==b?0:fresh(mode+a+','+b+';'+k));
  if(mode=='C')amo(m.filter(Boolean));
  E.push({a,b,m,mode,G:g[a],p:[a,b]});
 }
}
const D={};
const pair=([a,b])=>Math.min(a,b)*15+Math.max(a,b);
const dbl=(a,b)=>D[pair([a,b])];
if(project){
const H=E.filter(e=>e.mode=='H');
// A bearing a given projected point can have at most one other old point paired
for (let e of H) D[pair(e.p)]=fresh('D'+e.p);

for(let i of V) amo(V.map(j=>dbl(i,j)).filter(Boolean));
for(let e of H){
 let i=e.a,j=e.b;
 for(let k of V)if(e.m[k]&&g[k]==e.G)c(-e.m[k],...[dbl(i,j),dbl(i,k),dbl(j,k)].filter(Boolean));
 // each H contains each double partner of a point already on it
 for(let {a,b} of H){
  if(e.m[a])c(-dbl(a,b),...e.m[b]?[-e.m[b]]:[],e.m[a]);
  if(e.m[b])c(-dbl(a,b),...e.m[a]?[-e.m[a]]:[],e.m[b]);
 }
}
for(let [e,f] of subsets(H,2)){
 let o=e.p.filter(k=>f.p.includes(k));

 if(o.length){
   for(let k of V)if(e.m[k]&&f.m[k])c(-e.m[k],-f.m[k]); // fixed base Xk
 }
 // two H lines with >= two distinct projected common points must coincide
 let same=fresh('same'+e.p+'/'+f.p);
 if(o.length)c(-same);
 for(let [a,b] of subsets(V,2)){
  c(...[e.m[a],e.m[b],f.m[a],f.m[b]].filter(Boolean).map(x=>-x),same,...dbl(a,b)?[dbl(a,b)]:[])
 }
 for(let k of V){
  if(e.m[k])c(-same,...f.m[k]?[-f.m[k]]:[],e.m[k]);
  if(f.m[k])c(-same,...e.m[k]?[-e.m[k]]:[],f.m[k]);
 }
}
} else {
 // A group of size two permits either or both witness types.
 // Its H could be fictitious, so never impose projection constraints here.
 for(let k of V) for(let j of V) if(k!=j)
  amo(E.filter(e=>e.mode==="H"&&e.p.includes(j)).map(e=>e.m[k]).filter(Boolean));
}
// A triple may support more than one witness.
const trip=U=>E.flatMap(e=>e.p.every(a=>U.includes(a))?U.map(k=>e.m[k]).filter(Boolean):[]);
let safe=[];
// Order both sides of each group of size four to align doubled images.
if(project) for(let i=0;groups[i/4]=="4";i+=4){ c(-dbl(i,i+3)); c(-dbl(i+1,i+2)); c(-dbl(i+1,i+3),dbl(i,i+2)); }
let tmap={};for(let U of subsets(V,3)){
 let v=fresh('T'+U);
 c(-v,...trip(U));for(let a of trip(U))c(v,-a);
 tmap[U]=v
}
// With no common mark triple, all five old quadruples must already be marked.
const fid={};
const blocks=subsets(V,5).map(U=>{
 let f=fresh('F'+U);fid[U]=f;
 c(f,...subsets(U,3).map(a=>tmap[a]));
 return {U,f};
});
// A shared quadruple supporting >=3 such extensions must be a parallelogram.
let wid={};
for(let U of subsets(V,4)){
 let q=fresh('K'+U);wid[U]=q;
 let rows=V.filter(k=>!U.includes(k)).map(k=>fid[[...U,k].sort((a,b)=>a-b)]);
 for(let [a,b,d] of subsets(rows,3))c(-a,-b,-d,q);
}
// Apart from a parallelogram all replacement options use one common point.
for(let {U,f} of blocks){
 let R=V.filter(k=>!U.includes(k));
 const pp=R.map(k=>fresh('opp'+U+':'+k));amo(pp);
 let lists=subsets(U,4);
 amo(lists.map(a=>wid[a]));
 for(let a of lists)for(let j=0;j<7;j++){
  let w=fid[[...a,R[j]].sort((s,t)=>s-t)];
  c(-f,-w,wid[a],pp[j]);
 }
}
// No two fully marked six-sets can have five points in common.
for(let U of subsets(V,6)){
  let v=fresh('safe'+U); c(...trip(U),v);
  safe.push({U,v});
}
for(let U of subsets(V,5))amo(safe.filter(e=>U.every(a=>e.U.includes(a))).map(e=>e.v));
for(const row of clauses)for(const n of row)assert(Number.isInteger(n)&&n!==0&&Math.abs(n)<vNames.length);
process.stdout.write('p cnf '+(vNames.length-1)+' '+clauses.length+'\n'+clauses.map(t=>t.join(' ')+' 0').join('\n')+'\n');
