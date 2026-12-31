// Seven real numbers s0 < ... < s6 with s0 + s1 + s3 + s4 > 0.
// A componentwise comparison is used only when the four-sum is certainly positive.
// Repeated labels represent formal values of the symmetric formula, not triangles.
import assert from 'node:assert/strict';
const I = [0,1,2,3,4,5,6];
const sort = v => v.sort((i,j)=>i-j);
const positive = v => sort(v).every((j,k)=>j >= [0,1,3,4][k]);
const tri = (...t) => sort(t).reduce((n,x)=>7*n+x,0);
let strict = [], equal = [], windows = [];
for (let a of I) for (let b of I) if (a<=b)
  for (let u of I) for (let v of I) if (u<v && positive([a,b,u,v]))
    strict.push([tri(a,b,u),tri(a,b,v)]);
for (let [i,j] of [[0,2],[0,5],[0,6],[1,2],[1,3],[1,5],[2,3]]) {
  const W = I.filter(t=>t!=i && t!=j);
  assert(positive(W.slice(0,4)));
  windows.push(W.map(x=>{
    let [a,b,c,d] = W.filter(t=>t!=x);
    let forced = [];
    for (let t of I) if(t!==x) {
      let r = tri(t,a,d), s = tri(t,b,c);
      forced.push(t<x ? [s,r] : [r,s]);
    }
    return {pair:[tri(x,a,d),tri(x,b,c)],forced};
  }));
}
// Collapse equality classes. A directed strict cycle is impossible.
function feasible(){
  const parent = Array.from({length:343},(_,i)=>i);
  function root(i){ while(i!==parent[i]) i=parent[i]; return i; }
  for(const [a,b] of equal) parent[root(a)] = root(b);
  let edges = strict.map(([a,b])=>[root(a),root(b)]);
  while(edges.length) {
    const sources = new Set(edges.map(([a])=>a));
    const left = edges.filter(([,b])=>sources.has(b)); // remove all edges ending at sinks
    if(left.length===edges.length) return false;
    edges=left;
  }
  return true;
}
const hist=Array(windows.length+1).fill(0);
function search(k) {
  hist[k]++;
  if(k===windows.length) return;
  for (const {pair,forced} of windows[k]) {
    equal.push(pair); strict.push(...forced);
    if(feasible()) search(k+1);
    equal.pop(); strict.length-=forced.length;
  }
}
search(0);
assert.deepEqual(hist,[1,5,9,21,13,21,3,0]);
console.log(hist);

