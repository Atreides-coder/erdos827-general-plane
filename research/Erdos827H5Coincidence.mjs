// Reproduction: node Erdos827H5Coincidence.mjs
// See Erdos827-双曲线五点的碰撞边界.md. Standard JavaScript only.
"use strict";
// Number-coded Gaussian residue field with i^2=-1 over F_p.
const p = 1000003;
const mod = (x) => ((x %= p), x < 0 ? x + p : x);
const re = (x) => x % p,
  im = (x) => Math.floor(x / p);
const add2 = (x, y) => mod(re(x) + re(y)) + p * mod(im(x) + im(y));
const sub2 = (x, y) => mod(re(x) - re(y)) + p * mod(im(x) - im(y));
const neg = (x) => sub(0, x);
const mul2 = (x, y) =>
  mod(re(x) * re(y) - im(x) * im(y)) + p * mod(re(x) * im(y) + im(x) * re(y));
function assert(cond, msg = "inconsistent arithmetic") {
  if (!cond) throw Error(msg);
}
function pow(x, n) {
  let r = 1;
  for (; n > 0; n = Math.floor(n / 2)) {
    if (n % 2 === 1) r = mul(r, x);
    x = mul(x, x);
  }
  return r;
}
// F_{p^4} as F_{p^2}[s]/(s^2-1-i). Negative codes intern pairs.
let ext = [],
  index = new Map();
const C = 1 + p;
function pair(a, b) {
  if (!b) return a;
  let k = a + ":" + b;
  if (!index.has(k)) {
    ext.push([a, b]);
    index.set(k, -ext.length);
  }
  return index.get(k);
}
const split = (x) => (x < 0 ? ext[-x - 1] : [x, 0]);
function mul(x, y) {
  if (x >= 0 && y >= 0) return mul2(x, y);
  let [a, b] = split(x),
    [c, d] = split(y);
  return pair(
    add2(mul2(a, c), mul2(C, mul2(b, d))),
    add2(mul2(a, d), mul2(b, c)),
  );
}
function add(x, y) {
  if (x >= 0 && y >= 0) return add2(x, y);
  let [a, b] = split(x),
    [c, d] = split(y);
  return pair(add2(a, c), add2(b, d));
}
function sub(x, y) {
  if (x >= 0 && y >= 0) return sub2(x, y);
  let [a, b] = split(x),
    [c, d] = split(y);
  return pair(sub2(a, c), sub2(b, d));
}
function inv(x) {
  assert(x);
  if (x >= 0) return pow(x, p * p - 2);
  let [a, b] = split(x);
  return div(pair(a, neg(b)), sub2(sq(a), mul2(C, sq(b))));
}

const div = (x, y) => mul(x, inv(y)),
  sq = (x) => mul(x, x);
const neg1 = p - 1,
  ii = p;
function sqrt2(x) {
  if (im(x) == 0) {
    let v = pow(x, (p + 1) / 4);
    return sq(v) == x ? v : p * v;
  }
  let a = re(x),
    b = im(x),
    d = pow(mod(a * a + b * b), (p + 1) / 4);
  for (const D of [d, neg(d)]) {
    let u = pow(div(add(a, D), 2), (p + 1) / 4);
    let r = u + p * div(b, add(u, u));
    if (sq(r) == x) return r;
  }
  return null;
}
assert(pow(C, (p * p - 1) / 2) == neg1);
function sqrt(x) {
  assert(x >= 0);
  let r = sqrt2(x);
  if (r === null) r = pair(0, sqrt2(div(x, C)));
  assert(sq(r) == x);
  return r;
}
const qa = (x) => (x == 0 ? [] : [x]);
function trim(a) {
  while (a.length && !a[a.length - 1]) a.pop();
  return a;
}
function zip(a, b, op) {
  return trim(
    Array.from({ length: Math.max(a.length, b.length) }, (_, j) =>
      op(a[j] || 0, b[j] || 0),
    ),
  );
}
const minus = (a, b) => zip(a, b, sub);
function prod(a, b) {
  const r = Array(a.length + b.length).fill(0);
  for (let i = 0; i < a.length; i++)
    for (let j = 0; j < b.length; j++)
      r[i + j] = add(r[i + j], mul(a[i], b[j]));
  return trim(r);
}
function reduce(a, b, quot = false) {
  a = a.slice();
  let q = [],
    c = inv(b.at(-1));
  while (a.length >= b.length) {
    let k = a.length - b.length,
      g = mul(a.at(-1), c);
    q[k] = g;
    for (let j = 0; j < b.length; j++) a[k + j] = sub(a[k + j], mul(g, b[j]));
    trim(a);
  }
  if (quot) {
    assert(!a.length, "division");
    return Array.from(q, (x) => x || 0);
  }
  return a;
}
function gcd(a, b) {
  while (b.length) [a, b] = [b, reduce(a, b)];
  return a;
}
function subSets(A, n) {
  if (n == 0) return [[]];
  return A.flatMap((x, i) =>
    subSets(A.slice(i + 1), n - 1).map((S) => [x, ...S]),
  );
}
function pairs(A) {
  return subSets(A, 2);
}
function perm(A) {
  if (!A.length) return [[]];
  return A.flatMap((x) => perm(A.filter((y) => y !== x)).map((S) => [x, ...S]));
}
const lab = perm([2, 3, 4]);
const nums = [7, 13, 18, 31];
function old(varidx, other, sgn) {
  let r = nums.slice();
  r[varidx] = mul(sgn, nums[other]);
  let [a, b, c, d] = r;
  return [a, neg(a), b, c, d];
}
const tripleA = subSets([0, 1, 2, 3, 4], 3);
// Triple rows and their allowed comparisons after removing endpoint incidences.
function specs(I, J) {
  return tripleA.map((T) => {
    let W = subSets([...T, 5, 6], 3),
      Z = [];
    for (let [U, V] of pairs(W)) {
      let L = [...new Set([...U, ...V])],
        H = U.filter((x) => V.includes(x)),
        S = L.filter((x) => !H.includes(x));
      if (!L.includes(5) || !L.includes(6)) continue;
      let full = H.length == 1;
      function degree(i, r, j) {
        function m(e) {
          return full
            ? 2 * [U, V].filter((a) => a.includes(i) && a.includes(e)).length
            : +(L.includes(e) && (H.includes(i) || H.includes(e)));
        }
        return [
          full ? (H.includes(i) ? 8 : 4) : H.includes(i) ? 4 : 2,
          m(r),
          m(j),
        ];
      }
      let [d, a, b] = degree(6, J[0], J[1]),
        [h, x, y] = degree(5, I[0], I[1]);
      if (d == a + b || h == x + y) continue;
      Z.push({ T, U, V, H: H.sort(), S: S.sort(), d, a, b, full });
    }
    return Z;
  });
}
const specsAll = lab.map((I) => lab.map((J) => specs(I, J)));

function anchored(t) {
  return [ii, neg(ii)].map((a) => t.map((z) => add(z, div(a, z))));
}
function radius4(t, L) {
  let v = 1;
  for (let [j, k] of pairs([0, L[0], L[2]])) {
    let u = mul(t[j], t[k]);
    v = mul(v, add(u, inv(u)));
  }
  return v;
}
function circles(t, L, B) {
  let a = L[0],
    b = L[1],
    d = sub(t[b], t[a]),
    u = inv(mul(t[b], t[a])),
    W = add(1, sq(u)),
    r = radius4(t, L);
  if (!W || !r) return [null, null];
  let k = sqrt(sub(div(r, W), sq(d)));
  if (!k) return [null, null];
  let half = inv(2),
    out = [];
  for (let e of [k, neg(k)]) {
    let C = [ii, neg(ii)].map((g, l) =>
      mul(half, add(add(B[l][a], B[l][b]), mul(e, add(u, g)))),
    );
    let R = div(r, 4);
    for (let j of [a, b])
      assert(mul(sub(C[0], B[0][j]), sub(C[1], B[1][j])) == R);
    out.push({ C, R });
  }
  return out;
}
const shift = (a) => [0, ...a];
// A regular Y. X is specialized at a free coordinate, either finite or in a limit chart.
function direct(A, x, y, I, J) {
  let B = A.map((a) => a.slice());
  B[0][5] = 23;
  if (x.C[0] == 23) return true;
  B[1][5] = add(x.C[1], div(x.R, sub(23, x.C[0])));
  if (x.point) for (let k = 0; k < 2; k++) B[k][5] = x.point[k][0];
  let E = Array.from({ length: 7 }, () => Array(7));
  for (let b = 0; b <= 6; b++)
    for (let j = 0; j < b; j++) {
      let L =
        b < 6
          ? [0, 1].map((k) => qa(sub(B[k][b], B[k][j])))
          : [[sub(y.C[0], B[0][j]), 1], trim([y.R, sub(y.C[1], B[1][j])])];
      E[b][j] = L;
      E[j][b] = L.map((u) => u.map(neg));
    }
  const R = {};
  for (let S of subSets([0, 1, 2, 3, 4, 5, 6], 3)) {
    let [a, b, c] = S;
    let A = prod(E[a][b][0], E[c][b][1]),
      D = prod(E[a][b][1], E[c][b][0]);
    let area = minus(A, c == 6 ? shift(D) : D);
    R[S] = [
      pairs(S)
        .flatMap(([u, v]) => E[u][v])
        .reduce(prod, [1]),
      prod(area, area),
    ];
  }
  function mark(H, S) {
    let [u, v] = H,
      [a, b] = S;
    let h = [E[u][a][0], E[u][b][0], E[v][a][1], E[v][b][1]].reduce(prod, [1]);
    let k = [E[u][a][1], E[u][b][1], E[v][a][0], E[v][b][0]].reduce(prod, [1]);
    return minus(h, v == 6 ? [0, 0, ...k] : k);
  }
  let G = [],
    inf = true;
  for (let row of specsAll[I][J]) {
    let z = [1],
      r = false;
    for (let { U, V, H, S, d, a, b, full } of row) {
      let f = full
        ? minus(prod(R[U][0], R[V][1]), prod(R[U][1], R[V][0]))
        : mark(H, S);
      assert(f.length <= d + 1);
      if (!f.length) {
        r = true;
        z = [];
        break;
      }
      for (let [j, n] of [
        [0, a],
        [1, b],
      ])
        for (let k = 0; k < n; k++) f = reduce(f, E[6][lab[J][j]][0], true);
      r ||= f.length < d + 1 - a - b;
      z = prod(z, f);
    }
    G = gcd(G, z);
    inf &&= r;
    if (!inf && G.length == 1) return false;
  }
  return true;
}
function graph(C, check) {
  let M = C.map(() => []);
  for (let [i, j] of pairs(C.map((_, j) => j))) {
    let u = Math.floor(i / 2),
      v = Math.floor(j / 2);
    if (lab[u][1] == lab[v][1] || check(u, v, i % 2, j % 2, C[i], C[j])) {
      M[i].push(j);
      M[j].push(i);
    }
  }
  let max = (A) =>
    Math.max(
      0,
      ...A.map((i) => 1 + max(A.filter((j) => j > i && M[i].includes(j)))),
    );
  return [max(M.map((_, i) => i)), M];
}
function plain(v, e, sgn) {
  let t = old(v, e, sgn),
    B = anchored(t);
  let C = lab.flatMap((L) => circles(t, L, B));
  assert(C.every((x) => x));
  return graph(
    C,
    (u, v, sx, sy, a, b) => direct(B, a, b, u, v) && direct(B, b, a, v, u),
  );
}
// Each [v,dv] below is the value and first coefficient at h=i/e before reduction.
function boundary(varidx, other) {
  let A = nums.slice();
  A[varidx] = div(ii, nums[other]);
  let deriv = [0, 0, 0, 0, 0];
  deriv[varidx ? varidx + 1 : 0] = 1;
  if (!varidx) deriv[1] = neg1;
  const t = [A[0], neg(A[0]), ...A.slice(1)];
  const U = [ii, neg(ii)].map((c) =>
    t.map((v, k) => [add(v, div(c, v)), mul(deriv[k], sub(1, div(c, sq(v))))]),
  );
  assert(new Set(t).size == 5);
  for (let j of [0, 1])
    for (let [a, b] of pairs([0, 1, 2, 3, 4])) {
      if (U[j][a][0] === U[j][b][0]) {
        assert(mul(t[a], t[b]) == (j ? neg(ii) : ii));
        assert(U[j][a][1] !== U[j][b][1]);
        const pos = (r) => (r < 2 ? 0 : r - 1);
        assert(
          new Set([varidx, other, pos(a), pos(b)]).size == 2 &&
            pos(a) != pos(b),
        );
      }
    }
  return { t, deriv, U };
}
function center0(B, L, e) {
  let { t, deriv, U } = B,
    [a, b, c] = L;
  let r = inv(4),
    k = 0;
  for (let [i, j] of pairs([0, a, c])) {
    let h = mul(t[i], t[j]);
    if (sq(h) == neg1) {
      r = mul(r, mul(2, add(mul(t[i], deriv[j]), mul(t[j], deriv[i]))));
      k++;
    } else r = mul(r, add(h, inv(h)));
  }
  assert(k == 1 && r);
  if (e) [a, b] = [b, a];
  let Z = U[0][a][0],
    W = U[1][b][0];
  return {
    c: [
      [Z, sub(U[0][a][1], div(r, sub(U[1][a][0], W)))],
      [W, sub(U[1][b][1], div(r, sub(U[0][b][0], Z)))],
    ],
    r,
  };
}
const nullCell = [Infinity, 0];
// Tropical coefficients are pairs [lower bound on order, residue at that bound].
function lower(A, B) {
  return A[0] < B[0] ? A : A[0] > B[0] ? B : [A[0], add(A[1], B[1])];
}
const flips = (A) => A.map(([a, b]) => [a, neg(b)]);
function delta(A, B) {
  assert(A.length == B.length);
  return flips(B).map((e, j) => lower(A[j], e));
}
function times(A, B) {
  let h = Array.from({ length: A.length + B.length - 1 }, () => nullCell);
  for (let i = 0; i < A.length; i++)
    for (let j = 0; j < B.length; j++) {
      let [d, e] = A[i],
        [f, g] = B[j];
      h[i + j] = lower(h[i + j], [d + f, mul(e, g)]);
    }
  return h;
}
const timesall = (L) => L.reduce(times, [[0, 1]]);
function diff0(a, b) {
  if (a.inf) return [-0.5, a.lead];
  if (b.inf) return [-0.5, neg(b.lead)];
  return a[0] != b[0] ? [0, sub(a[0], b[0])] : [1, sub(a[1], b[1])];
}
// Nonzero radius on a chord tending to an isotropic direction.
function singular(B, L, far = false) {
  let U = B.U;
  let a = L[0],
    b = L[1];
  let flip = U[0][a][0] != U[0][b][0];
  let [Z, W] = flip ? [U[1], U[0]] : U;
  assert(Z[a][0] == Z[b][0] && Z[a][1] != Z[b][1] && W[a][0] != W[b][0]);
  let s = 23;
  if (far) {
    let f = div(
      mul(div(radius4(B.t, L), 4), sub(W[b][0], W[a][0])),
      sub(Z[a][1], Z[b][1]),
    );
    let pole = { inf: true, lead: sqrt(f) };
    return { point: flip ? [pole, [s, 0]] : [[s, 0], pole] };
  }
  let z = [
    Z[a][0],
    add(
      Z[a][1],
      mul(sub(Z[b][1], Z[a][1]), div(sub(s, W[a][0]), sub(W[b][0], W[a][0]))),
    ),
  ];
  return { point: flip ? [[s, 0], z] : [z, [s, 0]] };
}
function edges0(B, x, y, sw, move = -1) {
  let { U } = B,
    O = x.c || [],
    V = y.c;
  if (sw) {
    U = [...U].reverse();
    O = [...O].reverse();
    V = [...V].reverse();
  }
  let Z = U.map((a) => a.slice());
  if (x.point) {
    Z[0][5] = x.point[0];
    Z[1][5] = x.point[1];
  } else {
    Z[0][5] = [add(O[0][0], 23), O[0][1]];
    Z[1][5] = [O[1][0], add(O[1][1], div(x.r, 23))];
  }
  for (let k = 0; k < 2; k++)
    if (!Z[k][5].inf && (x.point ? Z[k][5][0] == 23 : k == 0)) {
      assert(!Z[k].slice(0, 5).some((u) => u[0] == Z[k][5][0]));
    }

  if (move == 1) {
    Z.reverse();
    V = [...V].reverse();
  }
  let E = Array.from({ length: 7 }, () => Array(7));
  for (let b = 0; b <= 6; b++)
    for (let j = 0; j < b; j++) {
      let L =
        b < 6
          ? [0, 1].map((k) => [diff0(Z[k][b], Z[k][j])])
          : [
              [diff0(V[0], Z[0][j]), [0, 1]],
              [[1, y.r], diff0(V[1], Z[1][j])],
            ];
      if (move >= 0 && b == 6) {
        let t0 = diff0(Z[0][5], V[0]);
        assert(t0[1]);
        L[0][0] = j == 5 ? nullCell : diff0(Z[0][5], Z[0][j]);
        let d = L[1][1];
        L[1][0] = lower([1, y.r], [d[0] + t0[0], mul(d[1], t0[1])]);
      }
      E[b][j] = L;
      E[j][b] = L.map(flips);
    }
  E.D = move >= 0 ? [diff0(Z[0][5], V[0]), [0, 1]] : [nullCell, [0, 1]];
  return E;
}
// In isotropic components the common factor in all squared circumradii is -1.
function polys0(E, I, J) {
  let R = {};
  for (let S of subSets([0, 1, 2, 3, 4, 5, 6], 3)) {
    let Z = S.map((a, j) => {
      let b = S[(j + 1) % 3],
        c = S[(j + 2) % 3];
      let h = times(E[a][b][0], E[c][b][1]),
        k = times(E[a][b][1], E[c][b][0]);
      if (a == 6) return delta(times(E.D, h), [...k, nullCell]);
      if (c == 6) return delta([...h, nullCell], times(E.D, k));
      if (b == 6) return null;
      return delta(h, k);
    }).filter((a) => a);
    let area = Z[0].map((a, j) =>
      Z.map((f) => f[j]).reduce((x, y) => (x[0] >= y[0] ? x : y)),
    );
    R[S] = [timesall(pairs(S).flatMap(([u, v]) => E[u][v])), times(area, area)];
  }
  function mark(H, S) {
    let [u, v] = H,
      [a, b] = S;
    let h = timesall([E[u][a][0], E[u][b][0], E[v][a][1], E[v][b][1]]);
    let k = timesall([E[u][a][1], E[u][b][1], E[v][a][0], E[v][b][0]]);
    return v == 6
      ? delta([...h, nullCell, nullCell], times(E.D, times(E.D, k)))
      : delta(h, k);
  }
  return specsAll[I][J].map((row) =>
    row.map((l) => {
      let { U, V, H, S, d, a, b, full } = l;
      const f = full
        ? delta(times(R[U][0], R[V][1]), times(R[U][1], R[V][0]))
        : mark(H, S);
      assert(f.length == d + 1);
      return { ...l, f };
    }),
  );
}
function init(f, n, d) {
  let m = Math.min(...f.map(([e, u], i) => e * d + i * n));
  return trim(f.map(([e, u], i) => (e * d + i * n == m ? u : 0)));
}
// At a fixed order n/d, take all nonzero roots in the residue algebraic closure.
function check0(E, J, rows, n, d) {
  let G = [];
  let [a, b] = lab[J].slice(0, 2).map((j) => init(E[6][j][0], n, d));
  assert(a.length && b.length);
  for (let row of rows) {
    let h = [1];
    for (let { U, V, H, S, f, a: u, b: v } of row) {
      let g = init(f, n, d);
      if (!g.length) {
        h = [];
        continue;
      }
      for (let j = 0; j < u; j++) g = reduce(g, a, true);
      for (let j = 0; j < v; j++) g = reduce(g, b, true);
      while (g.length && !g[0]) g.shift();
      h = prod(h, g);
    }

    G = gcd(G, h);
    if (G.length == 1) return false;
  }

  return G;
}
// A surviving coincidence in one component of X,Y is translated one more time.
function lift0(B, I, J, sx, sy, sw = false, move = -1) {
  let x = sx < 0 ? singular(B, lab[I], sx == -2) : center0(B, lab[I], sx),
    y = center0(B, lab[J], sy);
  let E = edges0(B, x, y, sw, move),
    rr = polys0(E, I, J);
  let choices = new Map();
  for (let { f } of rr.flat()) {
    for (let [i, j] of pairs(f.map((_, i) => i))) {
      let n = f[i][0] - f[j][0],
        d = j - i;
      if (!Number.isFinite(n)) continue;
      if (f.every(([m, u], l) => m * d + n * l >= f[i][0] * d + n * i))
        choices.set(n / d, [n, d]);
    }
  }
  for (let j of lab[J].slice(0, 2)) {
    const [[power, coeff]] = E[6][j][0];
    assert(coeff);
    choices.set(power, [power, 1]);
  }
  if (move >= 0) {
    choices.set(E.D[0][0], [E.D[0][0], 1]);
  } else {
    for (let j = 0; j < 2; j++) {
      let [[u, a], [v, b]] = E[6][5][j];
      if (a && b) choices.set(u - v, [u - v, 1]);
    }
  }
  let seq = [...choices].sort(([v], [w]) => v - w).map(([x, m]) => m);
  assert(seq.length);
  let M = [[seq[0][0] - 1, seq[0][1]]];
  for (let j = 0; j < seq.length; j++) {
    let [n, d] = seq[j],
      [u, v] = seq[j + 1] || [n + 1, d];
    M.push([n, d], [n + u, d + v]);
  }

  for (let [n, d] of M) {
    if (move >= 0 && n <= d * E.D[0][0]) continue;
    let G = check0(E, J, rr, n, d);
    if (G) {
      if (move >= 0 || !G.length) return true;
      for (let j = 0; j < 2; j++) {
        let g = init(E[6][5][j], n, d);
        if (g.length != 2 || !g[0] || reduce(G, g).length) continue;
        if (lift0(B, I, J, sx, sy, sw, j)) continue;
        while (G.length > 1 && !reduce(G, g).length) G = reduce(G, g, true);
      }
      if (G.length > 1) return true;
    }
  }
  return false;
}
function iso(v, e) {
  ext = [];
  index.clear();
  let B = boundary(v, e),
    A = anchored(B.t);
  let C = lab.flatMap((L, i) => {
    if (!radius4(B.t, L))
      return [0, 1].map((j) => ({
        zero: true,
        C: center0(B, L, j).c.map((u) => u[0]),
        R: 0,
      }));
    let c = circles(B.t, L, A);
    if (!c[0]) {
      assert(!add(1, sq(mul(B.t[L[0]], B.t[L[1]]))));
      return [{ sing: true }, { sing: true }];
    }
    return c;
  });
  // Retain the centre table, discard temporary extension elements between pairs.
  const persistent = ext.slice();
  const persistentKeys = new Map(index);
  return graph(C, (u, v, sx, sy, a, b) => {
    ext = persistent.slice();
    index = new Map(persistentKeys);
    if (!a.sing && !b.sing) {
      if (!b.zero && !direct(A, a, b, u, v)) return false;
      if (!a.zero && !direct(A, b, a, v, u)) return false;
      if (a.zero && b.zero) {
        for (let sw of [false, true])
          if (!lift0(B, u, v, sx, sy, sw) || !lift0(B, v, u, sy, sx, sw))
            return false;
      }
    }
    if (a.sing && !b.sing && !b.zero)
      return direct(A, { C: [0, 0], R: 0, ...singular(B, lab[u]) }, b, u, v);
    if (b.sing && !a.sing && !a.zero)
      return direct(A, { C: [0, 0], R: 0, ...singular(B, lab[v]) }, a, v, u);
    if (a.sing && b.zero)
      return lift0(B, u, v, -1, sy) && lift0(B, u, v, -2, sy);
    if (b.sing && a.zero)
      return lift0(B, v, u, -1, sx) && lift0(B, v, u, -2, sx);
    return true;
  });
}
for (let v = 0; v < 4; v++)
  for (let e = 0; e < 4; e++)
    if (v != e) {
      const summary = ([n, M]) => [n, M.reduce((a, L) => a + L.length, 0) / 2];
      let entries = [
        summary(plain(v, e, 1)),
        summary(plain(v, e, neg1)),
        summary(iso(v, e)),
      ];
      assert(entries.every(([n]) => n < 6));
      console.log(v, e, JSON.stringify(entries));
    }
