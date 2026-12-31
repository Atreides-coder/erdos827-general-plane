#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
nice -n 15 clang++ -O3 -std=c++20 Erdos827RichFive.cpp -o "$dir/rich"
nice -n 15 "$dir/rich" > "$dir/log"
cat "$dir/log"
nice -n 15 node Erdos827RichFive.mjs "$dir/log"
node <<'JS'
const assert=require('assert').strict
let pairs=[],tris=[]
for(let s=0;s<32;s++){
 const d=s.toString(2).split('1').length-1
 if(d===2)pairs.push(s)
 if(d===3)tris.push(s)
}
for(const v of [11,25]){
 const m=[[11,11],[11,11]]
 for(let j=0;j<1024;j++){
  const g=pairs.filter((p,i)=>j>>i&1)
  const n=t=>g.filter(p=>(p&t)===p).length
  if(tris.some(t=>t!==7&&t!==v&&!n(t)))continue
  if(n(7)%2||n(v)%2)continue
  const a=n(7)/2,b=n(v)/2
  m[a][b]=Math.min(g.length,m[a][b])
  assert(g.length>=3+a+b)
 }
 console.log("intersection",v===11?2:1,"minimum",m)
}
JS
