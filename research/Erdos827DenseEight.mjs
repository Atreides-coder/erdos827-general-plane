// node Erdos827DenseEight.mjs
// Exact integer proof for linear triple systems on 13 labels. No solver.
import assert from "node:assert/strict";
const choose2=n=>n*(n-1)/2;
const sum=a=>a.reduce((s,b)=>s+b,0);
const edges=a=>sum(a)/3;
const pairs=a=>sum(a.map(choose2));
function possible(a){
    const m=edges(a),q=pairs(a);
    if(!Number.isInteger(m)||q>choose2(m))return false;
    if(a.some(d=>q>choose2(m)-(d-3)*(m-d)))return false;
    for(let j=1;j<=a.length;j++){
        const s=sum(a.slice(0,j)),e=choose2(j);
        if(2*s>2*e+sum(a.slice(j).map(d=>Math.min(2*d,j))))return false;
        if(s>m+e || 2*s>3*m+e)return false;
    }
    return true;
}
// Enumerate distinct possible multisets of neighbor degrees. Deleting a
// vertex of degree d decreases exactly 2d other degrees by one.
function* moves(a,i){
    const d=a[i],b=a.filter((_,j)=>i!==j);
    function* select(start,left,done,n){
        if(!left){
            const child=done.concat(b.slice(start)).sort((x,y)=>y-x);
            if(possible(child))yield {child,n};
            return;
        }
        for(let j=start;j+left<=b.length&&b[j]>0;j++){
            if(j>start&&b[j]===b[j-1])continue;
            yield* select(j+1,left-1,done.concat(b.slice(start,j),[b[j]-1]),n.concat(b[j]));
        }
    }
    yield* select(0,2*d,[],[]);
}
const cache=new Map();
function win(a,need){
    if(a.length===8)return a[0]>0&&need===0;
    const key=a.join("")+":"+need;
    if(cache.has(key))return cache.get(key);
    for(let i=a.length-1;i>=0;i--){
        const d=a[i];
        if(d<2||d===a[i+1])continue;
        const required=Math.max(0,need-Number(d>=3));
        let all=true;
        for(const {child} of moves(a,i)){
            if(!win(child,required)){all=false; break;}
        }
        if(all){
            cache.set(key,true);
            return true;
        }
    }
    cache.set(key,false);
    return false;
}
let profiles=0,positive=0;
const exceptions=[],maxima=Array(27).fill(-1);
function generate(a,h){
    if(a.length<13){
        for(let d=0;d<=h;d++)generate(a.concat(d),d);
        return;
    }
    if(!possible(a))return;
    profiles++;
    const m=edges(a),q=pairs(a);
    maxima[m]=Math.max(maxima[m],q);
    if(2*q<9*m||m<14||a[0]<5){
        if(m>=15)assert(win(a,2));
        return;
    }
    positive++;
    assert(m>=14&&a[0]>=5);
    if(!win(a,2))exceptions.push(a);
}
generate([],6);
console.log({profiles,positive,exceptions:exceptions.length});
console.log("q maxima for m = 1,...,13",maxima.slice(1,14).join(" "));
assert.equal(positive,659);
assert.deepEqual(exceptions.map(a=>a.join("")).sort(),[
    "5444444444100","5544444444111","5554444431111","5554444441110","6444444441111","6444444444111"]);
for(const a of exceptions){
    console.log("exception",a.join(""),"m",edges(a),"q",pairs(a));
    if(a.join("")==="5554444441110"||pairs(a)*2===9*edges(a))continue;
    // These three cases have a degree-four vertex adjacent to a leaf.
    // Print every neighbor pattern not certified by the first recursion.
    let count=0;
    for(const {child,n} of moves(a,a.indexOf(4))){
        if(n.includes(1)){
            count++;
            assert(win(child,1));
        }
        if(!win(child,1))console.log("  uncertified neighbors",n.join(""));
    }
    assert(count>0);
    if(a.join("")==="5544444444111")for(const {child,n} of moves(a,a.indexOf(5)))
        if(n.filter(x=>x===1).length===3)assert(win(child,1));
}
// The last case is the affine plane of order 3 with one line replaced.
// See the short classification proof in the note.
let E=["036","048","057","138","147","156","237","246","258","345","678","019","02a","12b"];
const labels="0123456789abc".split("");
const deg=(E,x)=>E.filter(t=>t.includes(x)).length;
assert.equal(labels.map(i=>deg(E,i)).join(""),"5554444441110");
for(let i of labels)for(let j of labels)if(i!==j)
    assert(E.filter(t=>t.includes(i)&&t.includes(j)).length<=1);
const trace=[];
for(let i of "34610"){
    trace.push(deg(E,i));
    E=E.filter(t=>!t.includes(i));
}
assert.deepEqual(trace,[4,3,2,2,2]);
assert.deepEqual(E,["258"]);
console.log("last deletion",trace.join(","),"survivor",E[0]);
// Two equality cases with 9 core labels of degree at least 3 and 4 leaves.
const V=Array.from({length:9},(_,i)=>i);
const allpairs=V.flatMap(i=>V.slice(i+1).map(j=>[i,j]));
function* choose(items,k,start=0){
  if(!k){yield [];return;}
  for(let i=start;i+k<=items.length;i++)
      for(const t of choose(items,k-1,i+1))yield [items[i],...t];
}
function feasible(E,count=0,larger=0){
  if(!E.length)return false;
  if(count===5)return larger>=2;
  for(const i of V){
    const child=E.filter(t=>!t.includes(i)),d=E.length-child.length;
    if(d>=2&&feasible(child,count+1,larger+(d>=3)))return true;
  }
  return false;
}
for(const profile of ["6444444441111","5554444431111"]){
 let count=0;
 for(let p=0;p<=2;p++)for(const missing of choose(allpairs,2-p)){
   const degree=V.map(i=>8-missing.filter(t=>t.includes(i)).length);
   const remain=allpairs.filter(t=>!missing.includes(t));
   const need=V.map(i=>2*Number(profile[i])-degree[i]);
   if(need.some(n=>n<0))continue;
   const centers=p===2?V.flatMap(i=>V.slice(i).map(j=>[i,j])):p===1?V.map(i=>[i]):[[]];
   for(const cc of centers){
     let left=need.map((n,i)=>n-2*cc.filter(j=>i===j).length);
     if(left.some(n=>n<0))continue;
     let picked=cc.map((i,t)=>[i,9+2*t,10+2*t]);
     function complete(R){
       if(!R.length){
          assert.equal(picked.length,14);count++;
          assert(feasible(picked));
          return;
       }
       let [a,b]=R[0];
       for(const c of V){
          const i=R.findIndex(t=>t.includes(a)&&t.includes(c));
          const j=R.findIndex(t=>t.includes(b)&&t.includes(c));
          if(a===c||b===c||i<=0||j<=0)continue;
          picked.push([a,b,c]);complete(R.filter((_,k)=>k&&k!==i&&k!==j));picked.pop();
       }
     }
     function assign(R,leaf){
       const i=left.findIndex(d=>d>0);
       if(i<0){assert.equal(leaf,13);complete(R);return;}
       const pool=R.filter(t=>t.includes(i)&&t.every(v=>left[v]>0));
       for(const selection of choose(pool,left[i])){
         for(const t of selection)for(const v of t)left[v]--;
         for(const [j,t] of selection.entries())picked.push([...t,leaf+j]);
         assign(R.filter(t=>!selection.includes(t)),leaf+selection.length);
         picked.length-=selection.length;
         for(const t of selection)for(const v of t)left[v]++;
       }
     }
     assign(remain,9+2*p);
   }
 }
 console.log("profile",profile,count);
}
