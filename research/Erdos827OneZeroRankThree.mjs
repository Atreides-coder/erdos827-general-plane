import assert from 'node:assert/strict'
const W=[0,1,2,3], x=4, y=5;
// Laurent exponents for a,b,c with d=1/(abc), and x,y
const unit=[[1,0,0],[0,1,0],[0,0,1],[-1,-1,-1]];
function atom(t,u){
 const s=[];
 for(const [z,sig] of [[t,1],[u,-1]])for(const m of [...z.map(v=>[v]),z])for(const g of [-1,1]){
 let i=1,j=1,v=[0,0,0];
 for(const a of m) if(a==x)i+=g;else if(a==y)j+=g;else v=v.map((e,l)=>e+unit[a][l]*g);
 s.push([i,j,sig,...v]);
 }
 return s;
}
const atoms=W.map(i=>{
 const ans=[];
 for(const a of W)for(const b of W)for(const c of W)if(new Set([a,b,c,i]).size==4){
   ans.push(atom([a,b,x],[a,c,y]));
   if(a<b){ans.push(atom([a,b,x],[c,x,y]),atom([a,b,y],[c,x,y]));}
 }
 assert.equal(ans.length,12);return ans;
}).flat()
const ring=[null,Infinity,...unit.map(t=>[1,...t]),...unit.map(t=>[-1,...t.map(x=>-x)])];
function subst(atom,x,y){
 const M=new Map;
 next:for(let [i,j,s,a,b,c] of atom){
 let v=[a,b,c];
 for(const [z,e]of [[x,i],[y,j]]){
   if(z===null){if(e)continue next;}
   else if(z===Infinity){if(e!=2)continue next;}
   else {v=v.map((w,k)=>w+z[k+1]*e);s*=z[0]**e;}
 }
 M.set(String(v),(M.get(String(v))??0)+s);
 }
 return [...M.values()].every(x=>!x);
}
const symbolic=atoms.map(row=>ring.flatMap((u,i)=>ring.map((v,j)=>subst(row,u,v)?10*i+j:-1).filter(z=>z>=0)))
const p=10007;
function pow(a,n){let z=1;for(;n;n>>=1,a=a*a%p)if(n&1)z=z*a%p;return z;}
function lift(atom,D){
 let B=Array.from({length:9},()=>0)
 for(let [i,j,s,...alpha]of atom)B[3*i+j]=(B[3*i+j]+s*alpha.reduce((q,e,k)=>q*pow(D[k],(e+p-1)%(p-1))%p,1)+p)%p;
 return B;
}
const D=[2,7,19],M=4, n=(M+1)**2;
function multiples(B){
 const R=[];
 for(let i=0;i<=M-2;i++)for(let j=0;j<=M-2;j++){
 let r=Array(n).fill(0)
 for(let u=0;u<3;u++)for(let v=0;v<3;v++)r[(i+u)*(M+1)+j+v]=B[3*u+v];
 R.push(r);
 }return R;
}
const mult=atoms.map(row=>multiples(lift(row,D)))
function rank(rows){
 let r=0;
 for(let i=0;i<n;i++){
 let k=r;
 while(k<rows.length&&!rows[k][i])k++;if(k===rows.length)continue;
 [rows[k],rows[r]]=[rows[r],rows[k]];const u=pow((p+rows[r][i])%p,p-2),z=rows[r];
 for(let k=r+1;k<rows.length;k++)if(rows[k][i]){
 const q=rows[k][i]*u%p,w=rows[k];for(let j=i;j<n;j++)w[j]=(w[j]-q*z[j])%p;
 }
 r++;
 }
 return r;
}
const counts={},bad=[];
function visit(inds){
 if(inds.length<4){for(let j=0;j<12;j++)visit([...inds,12*inds.length+j]);return;}
 const symbols=symbolic[inds[0]].filter(j=>inds.every(i=>symbolic[i].includes(j)));
 for(const coord of [j=>j%10,j=>Math.floor(j/10)])assert(new Set(symbols.map(coord)).size<=4);
 const k=n-rank(inds.flatMap(i=>mult[i].map(row=>row.slice())));
 const key=k+'-'+symbols.length;counts[key]=(counts[key]??0)+1;
 if(k!=symbols.length)bad.push([inds,symbols,k]);
}
visit([]);console.log(counts,bad.slice(0,4))
assert.deepEqual(counts,{'4-4':1248,'2-2':19296,'5-5':48,'3-3':144})
assert.equal(bad.length,0)

// Alternative where R=F(d,x,y). Resultant in y at two irreducibility
// samples and the two split samples used by Erdos827SixPaschRankThree.
{
 const p=1103;
 function pow(a,n){let z=1;for(;n;n>>=1,a=a*a%p)if(n&1)z=z*a%p;return z;}
 function iv(a){assert(a%p);return pow(a,p-2)}
 const md=a=>(a%p+p)%p;
 const canon=v=>{while(v.length&&!v.at(-1))v.pop();return v}
 function mul(a,b){let c=Array(Math.max(0,a.length+b.length-1)).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=md(c[i+j]+a[i]*b[j]);return canon(c)}
 function sub(a,b){return canon(Array.from({length:Math.max(a.length,b.length)},(_,i)=>md((a[i]??0)-(b[i]??0))))}
 function div(a,b){assert(b.length);a=a.slice();const q=Array(Math.max(0,1+a.length-b.length)).fill(0);while(a.length>=b.length){let s=a.at(-1)*iv(b.at(-1))%p,r=a.length-b.length;q[r]=s;for(let j=0;j<b.length;j++)a[j+r]=md(a[j+r]-s*b[j]);canon(a)}return [q,a]}
 function rem(a,b){return div(a,b)[1]}
 function gcd(a,b){return b.length?gcd(b,rem(a,b)):a}
 function irr(f){
   let n=f.length-1,g=[0,1];
   for(let d=1;d<=Math.floor(n/2);d++){
     let z=[1];for(let b=p;b;b>>=1,g=rem(mul(g,g),f))if(b&1)z=rem(mul(z,g),f);
     g=z;assert.equal(gcd(sub(g,[0,1]),f).length,1);
   }
 }
 const eval1=(f,x)=>f.reduceRight((z,v)=>md(z*x+v),0)
 function system(D,mode){
   const C=v=>[0,1,2].map(j=>canon(v.filter((_,i)=>i%3===j)));
   const m=terms=>{
     let out=Array(9).fill(0)
     for(let [i,j,s,...alpha]of terms)out[3*i+j]=md(out[3*i+j]+s*alpha.reduce((q,e,k)=>q*pow(D[k],mdPow(e))%p,1));
     return C(out)
   };
   function mdPow(e){return (e+p-1)%(p-1)}
   const [c,b,a]=m(atom([mode<3?3:0,4,5],[0,1,2])),[f,e,d]=m(atom([0,1,4],mode==2?[2,4,5]:mode==4?[1,2,5]:[0,2,5]));
   const L=sub(mul(a,e),mul(b,d)),N=sub(mul(a,f),mul(c,d));
   const R=sub(mul(N,N),mul(L,sub(mul(b,f),mul(c,e))));
   let den=mode==2?[0,1]:[0,md(-D[2]),1];
   if(mode==3)den=mul(den,mul([md(-D[2]),1],[p-1,md(D[0]*D[1]*D[2])]));
   const [P,rest]=div(R,den);
   assert.equal(rest.length,0);assert.equal(P.length,[0,6,7,4,6][mode])
   return {P,L,N};
 }
 for(const mode of [1,2]){
   const D=mode==1?[36,9,81]:[144,9,81];
   const {P}=system(D,mode);irr(P);console.log('Irreducible, ascending coefficients',mode,P)
   const pts=mode==1?[-1096,3,9,747,875,979]:[-4,3,9,623,441,1025];
   const [a,b,c,d,x,y]=pts.map(t=>md(t*t));assert.equal(md(a*b*c*d),1)
   const sol=system([a,b,c],mode);
   assert(!eval1(sol.P,x));assert(eval1(sol.L,x));
   assert(!md(eval1(sol.L,x)*y+eval1(sol.N,x)))
   console.log('Split specialization',mode,'L=',eval1(sol.L,x));
 }
 for(const mode of [3,4]){
   const D=[4,9,81];
   const {P}=system(D,mode);irr(P);console.log('Five labels, irreducible, ascending coefficients',mode,P)
   const pts=mode==3?[4,3,9,77,603]:[8,3,9,146,848];
   const [a,b,c,x,y]=pts.map(t=>md(t*t));
   const sol=system([a,b,c],mode);
   assert(!eval1(sol.P,x));assert(eval1(sol.L,x));
   assert(!md(eval1(sol.L,x)*y+eval1(sol.N,x)))
   console.log('Five labels, split specialization',mode,'L=',eval1(sol.L,x));
 }
}

// Two zero quadruples. Coefficients for the fourteen possible comparisons
// on t,c,d,e,f, where cd=ef=h and ab=1/h. Coefficients are written for t.
{
 const p=1103,md=a=>(a%p+p)%p
 function iv(a){for(let i=1;i<p;i++)if(md(a*i)==1)return i;throw Error('nonunit')}
 const S=a=>md(a+iv(a))
 const F=(a,b,c)=>md(S(a)+S(b)+S(c)+S(a*b*c%p))
 const h=19,c=23,e=29,u=[c,md(h*iv(c)),e,md(h*iv(e))],r=[]
 assert.equal(new Set(u).size,4)
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(j!==i){
  const [k,l]=u.filter((_,v)=>v!==i&&v!==j)
  const z=u[i]*u[j]%p
  r.push([i,j,md(1+z),md(S(u[i])+S(u[j])-F(u[i],k,l)),md(1+iv(z))])
 }
 for(let j=2;j<4;j++){
  const [k,l]=u.filter((_,v)=>v!==0&&v!==j)
  const z=u[0]*u[j]%p,T=k*l%p
  r.push([4,j,md(z-T),md(S(u[0])+S(u[j])-S(k)-S(l)),md(iv(z)-iv(T))])
 }
 assert.equal(r.length,14)
 const bad=[]
 for(const [i,j,A,B,C] of r)for(const [k,l,D0,E,G0]of r){
   const D=G0*h%p,G=D0*iv(h)%p
   const res=md(md(A*G-C*D)**2-md(A*E-B*D)*md(B*G-C*E))
   if(!res)bad.push([i,j,k,l])
 }
 assert.deepEqual(bad,[[0,1,0,1],[1,0,1,0],[2,3,2,3],[3,2,3,2]])
 console.log('Two zeros, nonexcluded pairs in 196:',bad)
}
