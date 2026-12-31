// node Erdos827ThreePairsRankThree.mjs
// Requires Singular. Each row compares Q(a,b,c) with one specialization and tests all eight marked windows.
import {spawnSync} from "node:child_process";
import assert from "node:assert/strict";

function run(formal) {
 const cmd = [];
 const print = line=>cmd.push(line);
 const vals=formal?"a,-a,b,-b,c,-c":"7,-7,11,-11,17,-17";
 print('LIB "primdec.lib";ring K='+(formal?'(0,a,b,c)':'1000003')+',(x,y,t),dp;option(redSB);option(redTail);short=1;');
 print('ideal A='+vals+',t,-t,1;ideal B=A; B[9]=x;ideal C=1,1,1,1,1,1,1,1,y;');
 // Real and imaginary parts of each cleared complex point are B[i] and C[i]/A[i].
 // D(i,j,k,l) is the direction equation for base ij, observers k,l.
 print(`proc D(int i,int j,int k,int l){
 poly M,N,P,Q,U,V,W,Z;
 M=B[i]-B[k];N=C[i]*A[k]-C[k]*A[i];
 P=B[i]-B[l];Q=C[i]*A[l]-C[l]*A[i];
 U=B[j]-B[k];V=C[j]*A[k]-C[k]*A[j];
 W=B[j]-B[l];Z=C[j]*A[l]-C[l]*A[j];
 poly m=M*A[i]*A[k];poly p=P*A[i]*A[l];poly u=U*A[j]*A[k];poly w=W*A[j]*A[l];
 return ((m*p-N*Q)*(u*Z+w*V)-(m*Q+p*N)*(u*w-V*Z));
}
ideal I,J,H,L,G;
poly f,g,F,G0;
`);
 let size=0;
 const used=new Map();
 const id=E=>{
   if(!used.has(E.join(''))){
     print('H['+(++size)+']=D('+E.join(',')+');');
     used.set(E.join(''),size);
   }
   return 'H['+used.get(E.join(''))+']';
 };
 const as=(r,k)=>Array.from({length:r},(_,j)=>k(j));
 const keyE=U=>U.slice(0,2).sort().join("")+U.slice(2,4).sort().join("");
 for(const m of [0,1]){
   const s=m?5:7; // singleton, with positive sign
   const supports=T=>[...T.map(i=>[i,9,...T.filter(j=>i!==j)]),...(T.includes(s)?[[...T.filter(j=>j!==s),s,9]]:[])];
   const W=as(8,n=>[1+(n&1),3+((n>>1)&1),m?5:5+(n>>2),m?7+(n>>2):7]);
   for(const S of as(m?3:7,n=>[1+((n+1)&1),3+(((n+1)>>1)&1),5+((n+1)>>2)]))
   for(const U of supports([1,3,5]))for(const V of supports(S)){
     const key=m+" "+U.join("")+" "+V.join("");
     const h=id(U),g=id(V);
     print('f='+h+';g='+g+';I=std(ideal(f,g));J=std(sat(I,ideal(xy-1)));');
     // t is only an auxiliary variable in this count. Set it to zero to measure a 2-variable quotient.
     print('print("'+key+' "+string(vdim(std(J+ideal(t)))));');
     if(formal)continue;
     print('if(dim(std(J+ideal(diff(f,x)*diff(g,y)-diff(f,y)*diff(g,x))))>=0){print("ERR jacobian");}');
     print('if(dim(std(J+ideal(xy-1)))>=0){print("ERR saturation");}');
     print('L=J;G=J;');
     for(let T of W){
       const D=T.flatMap(k=>supports(T.filter(i=>i!==k))).map(e=>{
         const d=e.find(k=>k===7||k===8);
         let a=id(e);
         if(!d)return [a,0];
         const roots=[];
         for(let k=1;k<=6;k++){
           const E=e.map(i=>i===d?k:i);
           if(((new Set(E)).size<4&&E[2]!==E[3]) || [keyE(U),keyE(V)].includes(keyE(E)))
             roots.push(d===7?k:1+((k-1)^1));
         }
         assert(roots.length<=4);
         if(!roots.length)return [a,4];
         const S=roots.map(k=>"(t-A["+k+"])").join("*");
         print('F='+S+';G0=reduce('+a+',std(ideal(F)));if(reduce(G0,I)!=0){print("ERR remainder");}');
         print("H["+(++size)+"]=("+a+"-G0) div F;");
         return ["H["+size+"]",4-roots.length];
       });
       assert.equal(D.length,15);
       // The highest t-coefficient times a unit factorial gives the equation in the chart at infinity.
       print('F=1;G0=1;'+D.map(([d,v])=>'F=reduce(F*'+d+',L);G0=reduce(G0*'+("diff(".repeat(v)+d+",t)".repeat(v))+',G);').join('')+'L=std(L+ideal(F));G=std(G+ideal(G0));');
     }
     print('if(dim(G)>=0){ print("ERR infinite '+key+'"); } if(dim(L)>=0){print("ERR finite '+key+'");}');
   }
 }
 print('quit;');
 const r=spawnSync('Singular',['-q'],{input:cmd.join('\n')+'\n',encoding:'utf8',maxBuffer:16*1024*1024});
 assert.equal(r.status,0);
 assert.equal(r.stderr,'');
 const out=r.stdout.trim().split('\n');
 for(let row of out) assert.match(row,/^[01] [1-9]{4} [1-9]{4} [0-4]$/);
 assert.equal(out.length,111);
 return out;
}
const q=run(true),p=run(false);
assert.deepEqual(q,p);
console.log("Mode Seed1 Seed2 Length");
for(let row of q) console.log(row);
for(let m of [0,1]){
 const hist=[0,0,0,0,0];
 for(let row of q) if(row[0]===String(m)) hist[+row.slice(-1)]++;
 console.log("Mode",m,"length histogram",hist.join(","));
}
console.log("111 cases. Lengths agree. All specialized roots simple and off xy=1. Finite and infinite tests all empty.");
