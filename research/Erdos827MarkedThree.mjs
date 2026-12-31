// Exact certificate for a rank-three obstruction with a fully marked non-parallelogram pentad.
// Run node Erdos827MarkedThree.mjs with Singular on PATH. No file writes or remote input.
import {execFileSync} from 'node:child_process';
function singular(input){
 const text=execFileSync('Singular',['--no-rc','-q'],{input,encoding:'utf8',maxBuffer:8*1024*1024});
 if(/\?|ERROR|failed|warning/i.test(text)) throw new Error(text.slice(0,1500));
 return text.trim().split('\n');
}
import assert from 'node:assert/strict';
const V=[0,1,2,3,4];
const pairs=A=>A.flatMap((v,i)=>A.slice(i+1).map(w=>[v,w]));
const E=pairs(V);
const perms=A=>A.length?A.flatMap(a=>perms(A.filter(b=>b!==a)).map(P=>[a,...P])):[[]];
const PP=perms(V);
function relabel(Y,P){
 const R=[];
 for(let i of V) R[P[i]]=Y[i].map(k=>P[k]).sort();
 return R;
}
const key=Y=>Y.flat().join('');
function possible(Y){
 const C=new Map(E.map(e=>[e.join(''),new Set([e.join('')])]));
 for(let i of V){
 const k=Y[i].map(j=>[i,j].sort().join(''));
 const s=new Set([...C.get(k[0]),...C.get(k[1])]);
 for(let el of s) C.set(el,s);
 }
 for(let s of C.values()){
 const vs=[...s].join('');
 if((new Set(vs)).size<=s.size) return false;
 if(V.some(i=>vs.split(i).length>3)) return false;
 }
 return true;
}
const YL=[],used=new Set();let total=0;
function next(Y=[]){
 const i=Y.length;
 if(i===5){
  if(!possible(Y))return;
  total++;
  if(used.has(key(Y)))return;
  let T;
  for(let p of PP){
   const t=relabel(Y,p);
   used.add(key(t));
   if(!T&&t[4].join('')==='23'&&t[3].join('')==='14') T=t;
  }
  YL.push(T||Y);
 } else for(let e of E) if(!e.includes(i))next([...Y,e]);
}
next();assert.equal(total,1764);assert.equal(YL.length,18);

// Build the ambient equations once for each of the 18 patterns.
function ambient(i,Y,p=0){
 const code=[],pr=s=>code.push(s);
 pr('LIB "primdec.lib"; ring R='+p+',(t,s,v,u),dp; option(redSB);option(redTail);short=1;');
 pr('ideal Z,W,I,A;int j,k;poly h,n;');
 if(i===17){
 pr('h=1+u*s*t^2;n=(u+s)*(1+t);');
 pr('Z=n,(1+v)*h,(u+s)*h,0,(1+u)*h;W=u*v*s*t*n,u*s*(1+v)*h,v*(u+s)*h,0,v*s*(1+u)*h;');
 }else{
 pr('Z=0,1+u,1+v,u+s,v+t;W=0,v*s*t*(1+u),u*s*t*(1+v),v*t*(u+s),u*s*(v+t);');
 }
 const f=(X,j,c,d)=>'('+X+'['+(j+1)+']-'+X+'['+(c+1)+'])*('+X+'['+(j+1)+']-'+X+'['+(d+1)+'])';
 const sub=(a,b,c,d)=>f('Z',a,c,d)+'*'+f('W',b,c,d)+'-'+f('W',a,c,d)+'*'+f('Z',b,c,d);
 const eq=Y.map(([c,d],k)=>sub(...V.filter(j=>j!==k&&j!==c&&j!==d),c,d));
 const gs=['u','v','s','t',...(i===17?["h","n","t*u*s-1","t*u-1"]:[])];
 for(const [a,b] of E) for(const X of ['Z','W']) gs.push(X+'['+(a+1)+']-'+X+'['+(b+1)+']');
 for(let a of V)for(let b of V)if(b>a)for(let c of V)if(c>b){
 gs.push('(Z['+(a+1)+']-Z['+(c+1)+'])*(W['+(b+1)+']-W['+(c+1)+'])-(W['+(a+1)+']-W['+(c+1)+'])*(Z['+(b+1)+']-Z['+(c+1)+'])');
 }
 for(let j of V){
  const [a,b,c,d]=V.filter(z=>z!==j);
  const g=(X,a,b,c)=>'('+X+'['+(a+1)+']-'+X+'['+(b+1)+'])';
  gs.push([g('Z',a,c),g('Z',b,d),g('W',a,d),g('W',b,c)].join('*')+'-'+[g('W',a,c),g('W',b,d),g('Z',a,d),g('Z',b,c)].join('*'));
 }
 pr('I='+eq.join(',')+'; A='+gs.join(',')+';');
 pr('for(j=1;j<=5;j++){if(I[j]!=0){for(k=1;k<=ncols(A);k++){while(deg(gcd(I[j],A[k]))>0){I[j]=I[j] div gcd(I[j],A[k]);}}}}');

 return code.join('\n');
}
// For the first 17 patterns, take a linear section with no points at infinity.
function slices(i,Y){
 const lines=singular(ambient(i,Y)+'\n'+[
 'ideal J;intvec w=1,1,1,1;',
 'ring T=0,(t,s,v,u),lp;short=1;ideal K;setring R;',
 'I=std(I); for(k=1;k<=ncols(A)&&dim(I)>=1;k++){I=std(sat(I,ideal(A[k])));} print("dim "+string(dim(I)));',
 'if(dim(I)==1){',
 ' J=u+3v+13s+31t; for(j=1;j<=size(I);j++){J[j+1]=jet(I[j],deg(I[j]),w)-jet(I[j],deg(I[j])-1,w);} J=std(J); print("infinity "+string(dim(J)));',
 ' J=std(I+ideal(u+3v+13s+31t-101));print("fiber "+string(vdim(J)));setring T; K=fglm(R,J);print("P "+string(factorize(K[1],1)));print("Q "+string(K));setring R;',
 '}',
 'quit;'
 ].join('\n'));
 if(lines[0]==="dim -1"){console.log(i,key(Y),'empty');return [];}
 assert.equal(lines.length,5);assert.equal(lines[0],"dim 1");
 assert.equal(lines[1],"infinity 0");
 const d=Number(lines[2].split(' ')[1]);
 let F=lines[3].slice(2).split(','),[G,...q]=lines[4].slice(2).split(',');
 assert(q.length===3&&q.every((x,t)=>x.match(new RegExp('^[0-9]*'+['v','s','t'][t]+'(?![0-9])'))&&!x.replace(/^[0-9]*[vst]/,'').match(/[vst]/)));
 assert.equal(Number(G.match(/^\d*u(\d+)/)[1]),d);
 assert(F.reduce((a,b)=>a+Number(b.match(/^\d*u(\d+)/)[1]),0)===d);
 console.log(i,key(Y),'section',F.map(f=>+f.match(/^\d*u(\d+)/)[1]).join('+'));
 const conv=f=>f.match(/[+-]?[^+-]+/g).map(f=>{
 const [,a,X,t]=f.match(/^([+-]?\d*)([uvst]?)(\d*)$/);return [BigInt(a===''||a==='+'?1:a==='-'?-1:a), X==='u'?Number(t||1):0];
 });
 let r=[];
 let ps=[...Array(2001)].map((e,i)=>10009+2*i).filter(p=>{for(let j=3;j*j<=p;j+=2)if(!(p%j))return false;return true});
 for(let [j,f] of F.entries()){
 for(let p of ps){
 let mod=x=>((x%p)+p)%p;
 const poly=h=>{let l=conv(h).map(([a,t])=>[Number(a%BigInt(p)),t]);return u=>{let z=0;for(let [a,t] of l){while(t-->0)a=mod(a*u);z+=a}return mod(z)}};
 let P=poly(f);
 const inv=a=>{a=mod(a);if(!a)return 0;let z=1;for(let t=p-2;t;t>>=1){if(t&1)z=mod(z*a);a=mod(a*a)}return z};
 const Q=q.map((e,t)=>{let [,a,h]=e.match(/^([0-9]*)[vst](.*)$/);return [inv(Number(BigInt(a||1)%BigInt(p))),poly(h)]});
 if(!Q.every(e=>e[0]))continue;
 for(let u=1;u<p;u++)if(!P(u)){
 let [v,s,t]=Q.map(([a,b])=>mod(-a*b(u)));
 assert(!poly(G)(u)&&mod(31*t+13*s+3*v+u-101)===0);
 if(!v||!s||!t)continue;
 r.push([i,j,p,u,v,s,t].map(Number));break;
 }
 if(r.filter(e=>e[1]===j).length>=1)break;
 }
 }

 assert.equal(r.length,F.length);return r;
}
// The cyclic pattern uses elimination in t, with a separate treatment of two diagonal factors.
const cyclicEq=[
 'poly f=I[3];poly M=subst(f,u,0);poly L=(f-M) div u;',
 'if(f!=u*L+M || L!=(1+t-s*t)*(-v^2*t)+s*t || M!=-v^2*t+t*s+s-1){ERROR("bad L or M");}',
 'poly g=subst(I[4],u,-M) + (L-1)*subst(I[4],u,0);',
 'poly h2=subst(I[5],u,-M) + (L^3-1)*subst(I[5],u,0);',
 'poly a1=(I[5]-subst(I[5],u,0)) div u; poly a2=(a1-subst(a1,u,0)) div u;',
 'if(subst(I[4],u,0)+u*subst((I[4]-subst(I[4],u,0)) div u,u,0)!=I[4] || deg(a2-subst(a2,u,0))<0){ERROR("bad degree");}',
 'if(a2-subst(a2,u,0)!=u*subst((a2-subst(a2,u,0)) div u,u,0)){ERROR("bad cubic");}',
 'h2=h2+(L^2-1)*(-M)*subst(a1,u,0)+(L-1)*M^2*subst(a2,u,0);',
 'poly g1=g div ((t+1)*(ts-1)); poly h1=h2 div (t*(ts-1));',
 'if(g1*((t+1)*(ts-1))!=g || h1*t*(ts-1)!=h2){ERROR("inexact division");}',
 'g=g1;h2=h1; if(subst(g,t,0)!=v2*(1-s)){ERROR("bad constant");}'
].join('\n');
function cyclic(){
 const pre=ambient(17,YL[17])+'\n'+cyclicEq+'\n';
 const r=singular(pre+[
 'poly F=resultant(g,h2,t);',
 'print(string(factorize(F,1)));',
 'print(string(gcd(subst(g,s,v),subst(h2,s,v))));',
 'print(string(gcd(subst(g,s,v2),subst(h2,s,v2))));',
 'print(string(g));print(string(h2));',
 'quit;'
 ].join('\n'));
 assert.equal(r.length,5);
 const factors=r[0].split(','); const big=factors.filter(f=>f.length>100);
 assert.equal(big.length,1);
 assert.deepEqual(factors.filter(f=>f.length<=100).sort(),['v2-s','v+1','-s+v','v','s-1'].sort());
 assert.equal(r[1],'t2v5-t2v4-2tv4+2tv3+v3-v2');
 assert.equal(r[2],'tv6-tv4+v4-v2');
 const pm='ring R=10009,(t,s,v,u),dp;short=1;poly g='+r[3]+';poly h2='+r[4]+';\n';
 const checks=singular(pm+[
 'poly F='+big[0]+';',
 'print(string(subst(subst(F,s,201),v,73)));',
 'poly A2=subst(subst(g,v,73),s,201);poly A3=subst(subst(h2,v,73),s,201);',
 'print(string(deg(A2)));print(string(gcd(A2,A3)));',
 'quit;'
 ].join('\n'));
 assert.deepEqual(checks,['0','3','t-2022']);
 const s=201,v=73,t=2022,p=10009,u=4826;
 const L=(t*t%p)*((s-1)*v*v%p)-t*v*v+t*s,M=-t*v*v+t*s+s-1;
 assert(L%p!==0&&(L*u+M)%p===0);
 console.log(17,key(YL[17]),'resultant');return [[17,0,p,u,v,s,t]];
}
function test([k,j,p,u,v,s,t]){
 const Z0=179,W0=1837;
 const out=[],pr=s=>out.push(s);
let mod=x=>((x%p)+p)%p;
function inv(a){a=mod(a);assert(a);let z=1;for(let b=p-2;b;b>>=1){if(b&1)z=mod(a*z);a=mod(a*a)}return z}
const r=inv(u),a=inv(v),b=inv(s),c=inv(t);
let Z=[0,1+u,1+v,u+s,v+t,Z0],W=[0,1+r,1+a,r+b,a+c,W0];
if(k===17){let z=mod(mod((u+s)*(1+t))*inv(1+mod(t*t)*mod(u*s)));Z=[z,1+v,u+s,0,1+u,Z0];W=[mod(t*z),1+a,r+b,0,1+r,W0];}
let C=n=>new Map([[0,mod(n)]]);
let z=new Map([[1,1]]),w=new Map([[256,1]]);
function m(A,...R){for(let B of R){
 let T=new Map();for(let [a,x] of A)for(let [b,y] of B){let h=mod((T.get(a+b)||0)+x*y);if(h)T.set(a+b,h);else T.delete(a+b)}A=T;
}return A}
function d(A,B){let T=new Map(A);for(let [a,x] of B){let h=mod((T.get(a)||0)-x);if(h)T.set(a,h);else T.delete(a)}return T}
let zs=Z.map(x=>C(x-Z0)).concat([z]),ws=W.map(x=>C(x-W0)).concat([w]);
let dz=(i,j)=>d(zs[i],zs[j]),dw=(i,j)=>d(ws[i],ws[j]);
let D=(i,j,k)=>d(m(dz(i,k),dw(j,k)),m(dw(i,k),dz(j,k)));
let H=(i,j,k,l)=>d(m(dz(i,k),dz(i,l),dw(j,k),dw(j,l)),m(dw(i,k),dw(i,l),dz(j,k),dz(j,l)));
let R=(T)=>{
 let [i,j,k]=T;
 let N=m(dz(i,k),dw(i,k),dz(j,k),dw(j,k),dz(i,j),dw(i,j)),L=m(D(...T),D(...T));
 return [N,L]
};
function F(T,U){
 let A=T.filter(i=>U.includes(i)), B=T.filter(i=>!U.includes(i)),C=U.filter(i=>!T.includes(i));
 if(A.length===2)return H(...A,...B,...C);
 let [n,x]=R(T),[o,y]=R(U);return d(m(n,y),m(o,x))
}
const V=[0,1,2,3,4],X=5,Y=6;
const pairs=U=>U.flatMap((i,k)=>U.slice(k+1).map(j=>[i,j]));
const triples=U=>U.flatMap((i,k)=>pairs(U.slice(k+1)).map(A=>[i,...A]));
for(let [i,j] of pairs([...V,X])) assert(dz(i,j).size&&dw(i,j).size);
for(let T of triples([...V,X]))assert(D(...T).size===1);
for(let [i,[a,b]] of YL[k].entries()){
 let [j,l]=V.filter(x=>x!==i&&x!==a&&x!==b);
 assert.equal(H(j,l,a,b).size,0);
}
const tables=triples(V).map(T=>pairs(triples([...T,5,6])).filter(([U,V])=>[X,Y].every(i=>U.includes(i)||V.includes(i))).map(([U,V])=>F(U,V)));
let E=A=>[...A].map(([e,c])=>[e%256,e>>8,c]);
function edge(A,i){
 let e=E(A);
 let M=Math.max(...e.map(([x,y])=>[x,y,x+y,-x-y][i]));
 let g=e.filter(([x,y])=>[x,y,x+y,-x-y][i]===M);
 let K=new Map(g.map(([x,y,c])=>[i===0?y:x,c]));
 return K;
}
const degree=A=>Math.max(...A.keys());
function gcd(u,v){
 let A=new Map(u),B=new Map(v);
 while(B.size){
 let n=degree(B),c=inv(B.get(n));
 while(A.size&&degree(A)>=n){
 let D=degree(A); A=d(A,m(B,new Map([[D-n,mod(A.get(D)*c)]])));
 }
 [A,B]=[B,A];
 }
 return A;
}
function proveBoundary(W){
 let counts=[];
 for(let [n,U] of W.entries()){
 let low=0;
 for(let F of U){
 let V=E(F),maxX=Math.max(...V.map(([x])=>x)),maxY=Math.max(...V.map(([,y])=>y));
 let D=Math.max(...V.map(([x,y])=>x+y)),L=Math.min(...V.map(([x,y])=>x+y));
 low+=L;
 assert([2,4,6].includes(D));
 if(D===2)assert((maxX===1&&maxY===1&&F.has(257))||(maxX===2&&maxY===2&&F.has(2)&&F.has(512)));
 if(D===4)assert(maxX===2&&maxY===2&&F.has(514));
 if(D===6)assert(maxX===4&&maxY===4&&F.has(516)&&F.has(514+512));
 }
 assert.equal(low,33);
 for(let i=0;i<4;i++){
 let B=U.reduce((A,f)=>m(A,edge(f,i)),C(1));
 if(i===3)assert.equal(degree(B),33);
 if(!n)counts.push(B);else counts[i]=gcd(counts[i],B);
 }
 }
 assert.ok(counts[2].size===1);assert([0,1,3].every(i=>degree(counts[i])===0));assert.equal(degree(counts[2]),39);
}
proveBoundary(tables);
assert(tables.every(W=>W.length===33&&W.every(f=>f.size>0)));
function str(A){return [...A].map(([e,c])=>c+(e%256?'*z^'+e%256:'')+(e>=256?'*w^'+(e>>8):'')).join('+')||'0'}
pr('ring R='+p+',(z,w),dp; option(redSB); option(redTail); list W;');
for(let [i,Q] of tables.entries())pr('W['+(i+1)+']=ideal('+Q.map(str).join(',')+');');
pr('ideal I;poly f;int a,b,c,h,n,degmax;');
pr(`for(a=1;a<=33;a++){for(b=1;b<=33;b++){
 I=std(ideal(W[1][a],W[10][b]));
 if(dim(I)!=-1){
 for(c=2;c<=10 && dim(I)!=-1;c++){
 f=1;
 for(h=1;h<=33&&f!=0;h++){f=reduce(f*W[c][h],I);}
 if(f!=0){I=std(I+ideal(f));}
 }
 if(dim(I)!=-1){
 n=vdim(I);
 if(n>degmax){degmax=n;}
 if(n<1 || reduce(z^n,I)!=0 || reduce(w^n,I)!=0){ print("EXTRA "+string(a)+" "+string(b)+" "+string(I)); }
 }
 }
}}
print("max "+string(degmax));quit;`);

 const result=singular(out.join('\n'));
 assert.equal(result.length,1,result.join('\n').slice(0,400));
 assert.match(result[0],/^max \d+$/);
 console.log(' pass',k,j,p,u,v,s,t,result[0]);
}
for(let [i,Y] of YL.entries()){
 if(process.argv.length>2&&!process.argv.slice(2).includes(String(i)))continue;
 for(let rec of (i===17?cyclic():slices(i,Y)))test(rec);
}
