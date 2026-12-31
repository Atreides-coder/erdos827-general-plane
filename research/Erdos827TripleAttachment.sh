#!/bin/sh
# Recheck the rank-three extremal-five-point lemma, including label agreement.
set -eu
cd "$(dirname "$0")"
dir="$(mktemp -d)"
trap 'rm -rf "$dir"' EXIT
nice -n 15 Singular --no-rc -q Erdos827TripleAttachment.sing >"$dir/sing"
node - "$dir/sing" <<'JS'
const fs=require('fs'),a=require('assert').strict
const out=fs.readFileSync(process.argv[2],'utf8').trim().split(/\r?\n/)
const cpp=fs.readFileSync('Erdos827TripleAttachment.cpp','utf8')
a.equal(out.length,28)
for (const [name,tag,n] of [['single','single',8],['twice','double',20]]){
 const s=cpp.split(name+'={{')[1].split('}}')[0].split('},{').map(x=>tag+' '+x.replace(',',' ')).sort()
 a.equal(s.length,n)
 a.deepEqual(out.filter(l=>l.startsWith(tag+' ')).sort(),s)
}
console.log('characteristic zero: 8 single exclusions, 20 pair exclusions, labels match')
JS
nice -n 15 clang++ -std=c++20 -O2 Erdos827TripleAttachment.cpp -o "$dir/att"
nice -n 15 "$dir/att"
