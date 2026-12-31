/* Exact small-integer cross-check of the finite parts of the unique-hit proof.
   No assigned coordinates, solver, numerical tolerances or external dependencies. */
import assert from 'node:assert/strict';
const pairs=n=>n*(n-1)/2;
let graphs=0;
const equality=[];
for(let a=0;2*a<=12;a++) for(let b=0;2*a+3*b<=12;b++)
for(let c=0;2*a+3*b+4*c<=12;c++){
  const edges=[];
  let first=0;
  for(const [v,count] of [[2,a],[3,b],[4,c]])for(let t=0;t<count;t++){
    for(let j=1;j<v;j++)edges.push([first+j-1,first+j]);
    first+=v;
  }
  const k=edges.length, active=new Set();
  const degree=Array(12).fill(0);
  for (const [x,y] of edges){degree[x]++;degree[y]++}
  const m=degree.filter(d=>d===2).length;
  let W=0;
  for(let x=0;x<k;x++)for(let y=x+1;y<k;y++){
    const U=new Set([...edges[x],...edges[y]]);
    if(U.size<4)continue;
    active.add(x); active.add(y);
    // A third edge inside these four vertices would create a mark.
    if(edges.filter(([p,q])=>U.has(p)&&U.has(q)).length===2)W++;
  }
  const q=active.size, p=k>=7?b:0;
  assert(k<=9 && m===b+2*c);
  if(k>=7)assert(q===k && W===pairs(k)-m-c);
  const slack=10*q+3*m+p-4*W;
  assert(slack>=0);
  if(!slack){
    equality.push([a,b,c]);
    if(m>0 && p===0)assert(c>0);
  }
  graphs++;
}
console.log({graphs,equality});
let counts=0,max=-1,top=[];
for(let u=0;u<=13;u++)for(let v=0;v<=13;v++){
  // All bounds multiplied by four. Keep half an observer pair in the relaxation.
  const bound=10*(351-2*u)+21*(78-v)+6*(u+v);
  assert.equal(bound,4*1287-14*u-15*v);
  if(bound>max){max=bound;top=[]}
  if(bound===max)top.push([u,v]);
  counts++;
}
assert.equal(max,4*1287);
assert.deepEqual(top,[[0,0]]);
console.log({counts,maximum:max/4,top});
const cost=n=>pairs(Math.floor(n/2))+pairs(Math.ceil(n/2));
for(const n of [3,4]){
  assert(2*cost(n)+3*cost(3)>pairs(n));
}
console.log('Four-record reduction checked');
