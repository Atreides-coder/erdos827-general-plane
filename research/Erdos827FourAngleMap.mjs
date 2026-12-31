// Four windows indexed by the three old labels they use.
// A row compares R(xij)=R(yik). Its two old edges form a pair X,Y.
import assert from 'node:assert/strict';
const E=[3,5,9,6,10,12], W=[7,11,13,14], perms=[];
function gen(x){
  if(x.length===4){
    perms.push(e=>x.reduce((s,t,i)=>s+((e>>i)&1)*t,0));
    return;
  }
  for(const u of [1,2,4,8])if(!x.includes(u))gen([...x,u]);
}
gen([]);
const id=(X,Y)=>X.map((x,i)=>16*x+Y[i]).sort((u,v)=>u-v).join(',');
function label(X,Y){
  return perms.map(p=>id(X.map(p),Y.map(p))).sort()[0];
}
const classes = new Map(), counts=[0,0,0];
function visit(X,Y){
  if(X.length<4){
    const w=W[X.length];
    for(const x of E)if((x|w)===w&&!X.includes(x))
    for(const y of E)if(x!==y&&(y|w)===w&&!Y.includes(y))
      visit([...X,x],[...Y,y]);
    return;
  }
  counts[0]++;
  for(let i=0;i<4;i++)for(let j=0;j<i;j++)
    if((!(X[i]&X[j]))!==(!(Y[i]&Y[j])))return;
  counts[1]++;
  const cycle=(Z,i)=>Z.reduce((x,t,j)=>x^(i===j?0:t),0)===0;
  if(W.some((_,i)=>cycle(X,i)!==cycle(Y,i)))return;
  counts[2]++;
  const s=label(X,Y);
  if(!classes.has(s))classes.set(s,{X,Y,count:0});
  classes.get(s).count++;
}
visit([],[]);
console.log('counts',counts);
console.log('classes',[...classes.values()]);
assert.equal(classes.size,2);
assert(classes.has(label([3,9,5,6],[5,3,9,12])));
assert(classes.has(label([3,10,5,12],[5,3,12,10])));
