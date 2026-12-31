// node Erdos827SixReal.mjs
// Four six-point radius patterns. No floating point in the certificates.
// Coordinates are multiplied by 10^15, box half-width 10^7 in this scale.
import assert from 'node:assert/strict';
const Q=10n**15n, eps=10n**7n;
const examples=[
 ['identity',[0,1,2],[-73n,117n,47n,-50n],[-1846457890755119n,-515661765022698n,-486723141405240n,-558044689860291n]],
 ['transposition',[1,0,2],[81n,-34n,-58n,15n],[1413115528253714n,151356108271495n,517492801201500n,-1436276439171013n]],
 ['3-cycle',[1,2,0],[-25n,-13n,12n,-74n],[-331902631536100n,-1016810297698732n,-20089277722870n,758765326091905n]],
 ['Pasch',null,[123n,-70n,35n,68n],[1563059187672550n,-1338057440827140n,1302283882105162n,-110751579106798n]]
];
const abs=x=>x<0n?-x:x, min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
const I=x=>[x,x], plus=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a];
const prod=([a,b],[c,d])=>{const u=[a*c,a*d,b*c,b*d];return [u.reduce(min),u.reduce(max)]};
const norm=([a,b])=>max(abs(a),abs(b)), away=([a,b])=>a>0n||b<0n;
const sum=v=>v.reduce(plus,I(0n));
const exact=([a,b])=>{assert.equal(a,b);return a};
const range=n=>Array.from({length:n},(_,i)=>i);
const values=range(12), ind=range(4);
const D=(val,i)=>[val,...values.map(j=>I(i===j?1n:0n))];
const add=(a,b)=>a.map((x,i)=>plus(x,b[i])), sub=(a,b)=>add(a,b.map(neg));
const mul=(a,b)=>[prod(a[0],b[0]),...values.map(j=>plus(prod(a[j+1],b[0]),prod(a[0],b[j+1])))];
const sq=a=>mul(a,a), sc=(k,a)=>mul(D(I(k),-1),a);
const det=M=>M.length===0?I(1n):sum(M[0].map((a,j)=>prod(j%2?neg(a):a,det(M.slice(1).map(r=>r.filter((_,k)=>k!==j))))));
const drop=(M,i,j)=>M.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
const cofactor=(M,i,j)=>{const z=det(drop(M,i,j));return (i+j)%2?neg(z):z};
const J=(L,i,j)=>L.map(a=>[a[2*i+1],a[2*i+2],a[2*j+1],a[2*j+2]]);
const pairs=[],triples=[],quads=[];
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
   pairs.push([i,j]);
   for(let k=j+1;k<6;k++){
      triples.push([i,j,k]);
      for(let l=k+1;l<6;l++)quads.push([i,j,k,l]);
   }
}
function verify(name,pi,base,last){
  const center=[0n,0n,Q,0n,...base.map(x=>x*(Q/100n)),...last];
  const T=[0,1,2], A=T.map(i=>[...T.filter(j=>j!==i),i+3]);
  const B=pi?pi.map((p,i)=>[i,...T.filter(j=>j!==p).map(j=>j+3)]):[[3,4,5]];
  const classes=pi?[A,B]:[[...A,...B]];
  const intended=new Set(), code=t=>t.reduce((n,i)=>n|(1<<i),0);
  const key=(t,u)=>[code(t),code(u)].sort((a,b)=>a-b).join(',');
  const windows=new Set();
  for(const col of classes)for(const t of col)for(const u of col)if(code(t)<code(u)){
    intended.add(key(t,u));windows.add(code(t)|code(u));
  }
  assert.equal(intended.size,6);
  assert.deepEqual(windows,new Set(range(6).map(i=>63-(1<<i))));
  function equations(rad,check){
    const x=center.map((a,i)=>D(i<8?I(a):[a-rad,a+rad],i));
    const dx=(i,j)=>sub(x[2*i],x[2*j]),dy=(i,j)=>sub(x[2*i+1],x[2*j+1]);
    const d=(i,j)=>add(sq(dx(i,j)),sq(dy(i,j)));
    const area=(i,j,k)=>sub(mul(dx(i,k),dy(j,k)),mul(dy(i,k),dx(j,k)));
    const N=([i,j,k])=>mul(d(i,j),mul(d(i,k),d(j,k)));
    const eq=(t,u)=>sub(mul(N(t),sq(area(...u))),mul(N(u),sq(area(...t))));
    const rows=classes.flatMap(col=>col.slice(1).map(t=>eq(col[0],t)));
    // A transversal similarity-invariant slice of the Pasch family.
    if(!pi)rows.push(
      sub(add(add(d(2,4),sc(2n,d(3,5))),add(sc(3n,d(4,5)),d(2,5))),
          add(add(d(0,2),sc(3n,d(1,3))),sc(4n,d(0,1)))));
    assert.equal(rows.length,4);
    if(check){
      for(const t of triples)assert(away(area(...t)[0]));
      for(const [i,j,k,l] of quads){
        const h=add(mul(area(i,j,l),d(k,l)),add(mul(area(j,k,l),d(i,l)),mul(area(k,i,l),d(j,l))));
        assert(away(h[0]));
      }
      let count=0;
      for(const t of triples)for(const u of triples)if(code(t)<code(u)&&!intended.has(key(t,u))){
         assert(away(eq(t,u)[0]));count++;
      }
      assert.equal(count,184);
      for(const [i,j] of pairs)assert(away(det(J(rows,i,j))));
    }
    return rows;
  }
  const f=equations(0n,false),g=equations(eps,true);
  const M=J(f,4,5),N=J(g,4,5),d=exact(det(M));
  assert(d!==0n);
  const adj=ind.map(i=>ind.map(j=>cofactor(M,j,i)));
  const dot=(row,col)=>sum(row.map((a,j)=>prod(a,col[j])));
  let worst=0n;
  for(const i of ind){
     const linear=ind.map(j=>{
       const delta=I(i===j?d:0n);
       assert.equal(exact(dot(adj[i],M.map(r=>r[j]))),exact(delta));
       return norm(plus(delta,neg(dot(adj[i],N.map(r=>r[j])))));
     }).reduce((a,b)=>a+b,0n);
     const bound=norm(dot(adj[i],f.map(a=>a[0])))+eps*linear;
     assert(bound<eps*abs(d));
     worst=max(worst,(1000000n*bound+eps*abs(d)-1n)/(eps*abs(d)));
  }
  console.log(name,'OK, 6 windows, 184 unequal pairs, 15 invertible minors, contraction upper bound',String(worst)+'/1000000');
}
for(const e of examples)verify(...e);
