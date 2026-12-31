// node Erdos827ParMarked.mjs | Singular -q
// Equations over Q, variables u,v for one side, x,y for the fifth point.
import assert from 'node:assert/strict';
const V=[0,1,2,3], all=[...V,4], opp=i=>3-i;
const P=[['0','0'],['1','0'],['u','v'],['(1+u)','v'],['x','y']];
const diff=(a,b)=>P[a].map((p,i)=>'('+p+'-'+P[b][i]+')');
const mul=([a,b],[c,d])=>['('+a+'*'+c+'-'+b+'*'+d+')','('+a+'*'+d+'+'+b+'*'+c+')'];
const det=([a,b],[c,d])=>'('+a+'*'+d+'-'+b+'*'+c+')';
const D=(a,b,c,d)=>det(mul(diff(c,a),diff(c,b)),mul(diff(d,a),diff(d,b))); // a,b are observers
const perm=V.flatMap(i=>V.filter(j=>j!=i&&j!=opp(i)).map(j=>[i,j,opp(j),opp(i),4]));
const pairs=t=>t.flatMap((a,i)=>t.slice(i+1).map(b=>[a,b]));
const opts=V.map(i=>pairs(all.filter(a=>a!=i)).filter(([a,b])=>b!=4?opp(a)!=b:a!=opp(i)));
const tr=(w,p)=>{let h=[];for(let i of V)h[p[i]]=w[i].map(a=>p[a]).sort();return h};
const key=w=>w.map(e=>e.join('')).join('.');
const types=new Map();
assert.deepEqual(opts.map(a=>a.length),[4,4,4,4]);
const orbits=new Map(), fixed=perm.map(()=>0);
for(let z=0;z<256;z++){
 let w=V.map(i=>opts[i][(z>>(2*i))&3]);
 let images=perm.map(p=>key(tr(w,p)));
 images.forEach((v,i)=>{if(v===key(w)) fixed[i]++});
 let k=images.sort()[0];
 orbits.set(k,1+(orbits.get(k)||0));
 if(k==key(w)) types.set(k,w);
}
assert.deepEqual(fixed.sort((a,b)=>a-b),[0,0,4,4,16,16,16,256]);
assert.equal(types.size,39);
assert.equal(orbits.size,39);
for(const [k,w] of types) assert.equal(new Set(perm.map(p=>key(tr(w,p)))).size,orbits.get(k));
let pr=console.log;
pr('LIB "elim.lib"; ring R=0,(x,y,u,v),dp; option(redSB);');
let avoid=['v','u',D(0,3,1,4)];
for(let [i,j] of pairs(V)) avoid.push(det(diff(i,4),diff(j,4)));
for(let i of V){
 let [a,b,c]=V.filter(z=>i!=z);
 avoid.push(det(mul(diff(a,c),diff(b,4)),mul(diff(a,4),diff(b,c))));
}
pr('ideal avoid='+avoid.join(',')+';');
pr('if(typeof(sat(ideal(u),ideal(v)))!="ideal"){ERROR("Expected sat to return ideal");}');
pr('proc ck(ideal I,string s){int j; I=std(I); for(j=1;j<=size(avoid) && dim(I)>-1;j++){I=std(sat(I,ideal(avoid[j])));} print(s+" "+string(dim(I))+" "+string(vdim(I)));}');
for(let [k,w] of types){
 let eq=w.map(([a,b],i)=>D(a,b,...all.filter(j=>j!=i&&j!=a&&j!=b)));
 pr('ck(ideal('+eq.join(',')+'),"'+k+'");')
}
pr('quit;');

