// Run after Erdos827SixComplement.cpp. Check lengths for the selected orbit representatives.
import {readFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import assert from 'node:assert/strict';
const log=readFileSync(process.argv[2],"utf8").trim().split("\n").map(t=>t.split(" "));
const jobs=log.filter(r=>r[0]==="job");
assert.equal(jobs.length,5);
assert.deepEqual(log[0],['sample','1000003','8','-8','11','-11','17','-17']);
const key=s=>s.slice(4)+s.slice(0,4);
const one=v=>1+Number(v);
for(const formal of [true,false]){
 let cmd=`LIB "primdec.lib";
 ring K=${formal?'(0,a,b,c)':'1000003'},(x,y),dp;
 option(redSB);option(redTail);short=1;
 ideal U=${formal?'a,-a,b,-b,c,-c':'8,-8,11,-11,17,-17'},x;
 ideal V=${formal?'1/a,-1/a,1/b,-1/b,1/c,-1/c':'1/8,-1/8,1/11,-1/11,1/17,-1/17'},y;
 proc M(int i,int j,int k,int l){
   poly m=U[k]-U[i];poly n=V[k]-V[i];poly p=U[k]-U[j];poly q=V[k]-V[j];
   poly r=U[l]-U[i];poly s=V[l]-V[i];poly t=U[l]-U[j];poly u=V[l]-V[j];
   return((m*p-n*q)*(r*u+s*t)-(m*q+n*p)*(r*t-s*u));
 }
 proc cy(int i,int j,int k){
   poly m=U[i]-U[k];poly n=V[i]-V[k];poly p=U[j]-x;poly q=V[j]-y;
   poly r=U[j]-U[k];poly s=V[j]-V[k];poly t=U[i]-x;poly u=V[i]-y;
   return((m*p-n*q)*(r*u+s*t)-(m*q+n*p)*(r*t-s*u));
 }
 ideal J;poly f,g,H;
 `;
 const counts=[];
 for(const [,a,b,l] of jobs){
   let id=b+a; // in increasing curve index
   let extra=new Set();
   for(const [,t,k,v] of log.filter(r=>r[0]==="invalid"&&r[1]===id)){
    extra.add(k==="iso"?"((x-U["+one(v)+"])^2+(y-V["+one(v)+"])^2)":"cy("+[...v].map(one).join(',')+")");
   }
   const actual=log.filter(r=>r[0]==="ok"&&r[1]===id).length;
   const skip=log.filter(r=>r[0]==="invalid"&&r[1]===id).length;
   assert.equal(actual+skip,+l,id);
   counts.push(actual);
   const m=t=>"M("+[...t].map(one).join(",")+")";
   cmd+="f="+m(a)+";g="+m(b)+";H="+['(x*y-1)',...extra].join('*')+";J=std(sat(ideal(f,g),ideal(H)));print(vdim(J));\n";
   if(!formal)cmd+='if(dim(std(J+ideal(H)))>=0 || dim(std(J+ideal(diff(f,x)*diff(g,y)-diff(f,y)*diff(g,x))))>=0){print("error");}\n';
 }
 const res=spawnSync('Singular',['--no-rc','-q'],{input:cmd+'quit;\n',encoding:'utf8',maxBuffer:16*1024*1024});
 assert.equal(res.status,0);assert.equal(res.stderr,"");
 const lines=res.stdout.trim().split("\n");
 for(let i=0;i<jobs.length;i++)if(lines[i]!==String(counts[i]))console.log(jobs[i].join(' '),lines[i],"expected",counts[i]);
 assert.deepEqual(lines,counts.map(String));
 console.log(formal?'Q(a,b,c)':'F1000003 simple and admissible',jobs.length,"systems, total length",counts.reduce((a,b)=>a+b));
}


// Graphs of ijXY on six anchors. Each independent triple must be hit by X or Y.
const hist={};
for(let g=0;g<1<<15;g++){
 let edges=0,pos=0,tri=0,empty=[],adj=Array(6).fill(0);
 for(let i=0;i<6;i++)for(let j=0;j<i;j++)if(g>>pos++&1){
    edges++;adj[i]|=1<<j;adj[j]|=1<<i;
 }
 if(edges>6)continue;
 for(let i=0;i<6;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){
   const n=(adj[i]>>j&1)+(adj[i]>>k&1)+(adj[j]>>k&1);
   if(n===0)empty.push((1<<i)|(1<<j)|(1<<k));
   if(n===3)tri++;
 }
 if(empty.length>2)continue;
 assert.equal(edges,6);
 const overlap=empty.length===2?(empty[0]&empty[1]).toString(2).replaceAll('0','').length:'-';
 const id=[empty.length,tri,overlap].join(',');
 hist[id]=(hist[id]??0)+1;
 if(!empty.length)assert(adj.every(x=>x.toString(2).replaceAll('0','').length===2)&&tri===2);
}
assert.deepEqual(hist,{'2,1,2':360,'2,2,2':90,'2,0,0':60,'0,2,-':10});
console.log('graphs at six edges (empty triples, triangles, overlap)',JSON.stringify(hist));
