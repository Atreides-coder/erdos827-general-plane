// No dependencies. Bit j denotes point j, from 0 to 5.
// node Erdos827SixLinear.mjs --list prints a representative for each orbit.
import assert from 'node:assert/strict'

const V = 63, X = 16, Y = 32
const bits = m => [1, 2, 4, 8, 16, 32].filter(b => b & m)
const triples = Array.from({length:64}, (_,i) => i).filter(m => bits(m).length === 3)
const perm = a => a.length
    ? a.flatMap(x => perm(a.filter(y => x !== y)).map(rest => [x, ...rest]))
    : [[]]
const maps = []
for (const p of perm([1,2])) for (const q of perm([4,8])) for (const d of perm([X,Y])) {
    const f = [...p, ...q, ...d]
    maps.push(Array.from({length:64}, (_,s) =>
        f.reduce((k,r,j) => k + (s & (1 << j) ? r : 0), 0)))
}
function code(L, P) {
    return L.map(e => e.map(x => P[x]).sort((a,b) => a-b))
        .sort((a,b) => a[0]-b[0] || a[1]-b[1]).flat()
        .map(x => String(x).padStart(2, '0')).join(' ')
}
function valid(L) {
    let R = Array.from({length:64}, (_,i) => i), joins = 0
    for (const [a,b] of L) {
        const c = R[a], d = R[b]
        if (c !== d) joins++
        R = R.map(x => x === d ? c : x)
    }
    for (const i of bits(V)) {
        let count = 0
        for (const a of triples) for (const b of triples)
            if (a < b && R[a] === R[b] && !((a|b) & i)) count++
        if (count !== 1) return false
    }
    assert.equal(joins, 4)
    return true
}
const orbits = new Set()
let labels = 0
for (const [u,a,b,c] of perm([1,2,4,8])) {
    const A = u|a|X, B = u|b|Y, C = c|X|Y
    for (const r of triples) for (const s of triples) {
        if (r >= s || (r|s) !== (V^u)) continue
        const L = [[7,11], [A,B], [B,C], [A,C], [r,s]]
        if (!valid(L)) continue
        labels++
        orbits.add(maps.map(p => code(L,p)).sort()[0])
    }
}
assert.equal(labels, 272)
assert.equal(orbits.size, 36)
if (process.argv.includes('--list')) {
    for (const line of [...orbits].sort()) console.log(line)
} else {
    console.log({labels, orbits:orbits.size})
}
