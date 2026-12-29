// Exact characteristic-zero exclusion of the nonzero-phase branch of M=5, r=6, mask 467.
// Reproduces the specialized witness recurrence and a modular Bezout certificate.
// Uses only JavaScript BigInt; no floating point and no external packages.
'use strict';

const mod = 23n;
const modn = x => ((x % mod) + mod) % mod;
const trim = a => {
  while (a.length && a[a.length - 1] === 0n) a.pop();
  return a;
};
const add = (a, b) => {
  const r = Array(Math.max(a.length, b.length)).fill(0n);
  for (let i = 0; i < r.length; i++) r[i] = (a[i] || 0n) + (b[i] || 0n);
  return trim(r);
};
const scale = (a, c) => trim(a.map(x => x * c));
const mul = (a, b) => {
  if (!a.length || !b.length) return [];
  const r = Array(a.length + b.length - 1).fill(0n);
  for (let i = 0; i < a.length; i++)
    for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
  return trim(r);
};
const pow = (a, k) => {
  let r = [1n], x = a.slice(), n = k;
  while (n > 0) {
    if (n & 1) r = mul(r, x);
    n >>= 1;
    if (n) x = mul(x, x);
  }
  return r;
};
const binom = (n, k) => {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 1; i <= Math.min(k, n - k); i++)
    r = r * BigInt(n - i + 1) / BigInt(i);
  return r;
};
const shift = (a, k) => [...Array(k).fill(0n), ...a];
const eq = (a, b) => {
  const n = Math.max(a.length, b.length);
  for (let i = 0; i < n; i++)
    if ((a[i] || 0n) !== (b[i] || 0n)) return false;
  return true;
};

// Mask 467 has centroid indices {5,6,9,11,12,13} and free indices
// {7,8,10,14,15,16,17,18}. In the nonzero-active phase branch the
// exact phase classification gives alpha_8=alpha_10=alpha_18=1,
// all other free phases zero. Simple-root Hensel uniqueness makes
// y_8=y_10=y_18=q exactly; c0=13 and H0(0)=13 is a unit, so
// zero-phase free witnesses are exactly 0.
const centroid = new Set([5, 6, 9, 11, 12, 13]);
const y = {};
for (let i = 5; i <= 18; i++) y[i] = centroid.has(i) ? [1n] : [];
y[8] = [0n, 1n];
y[10] = [0n, 1n];
y[18] = [0n, 1n];

// Descend b_i = -sum_{j>i} C(20-i,j-i) b_j y_i^(j-i), b_20=1,b_19=-1.
const b = {20: [1n], 19: [-1n]};
for (let i = 18; i >= 5; i--) {
  let s = [];
  for (let j = i + 1; j <= 20; j++) {
    const term = scale(mul(b[j], pow(y[i], j - i)), binom(20 - i, j - i));
    s = add(s, term);
  }
  b[i] = scale(s, -1n);
}

// E(q)=f(1)/19 = -1+sum_{i=5}^{18} C(20,i)/19*b_i.
let E = [-1n];
for (let i = 5; i <= 18; i++) {
  const c = binom(20, i);
  if (c % 19n !== 0n) throw new Error(`C(20,${i}) not divisible by 19`);
  E = add(E, scale(b[i], c / 19n));
}
// Since f(q)=0 and f has the exact factor q^5, define F(q)=f(q)/q^5.
let F = [];
for (let i = 5; i <= 20; i++)
  F = add(F, shift(scale(b[i] || [], binom(20, i)), i - 5));

const expectedE = [
  -8818498367n, 119618815660n, -595748321990n, 1463245349280n,
  -1954730902410n, 1444817396880n, -551442691800n, 84356672400n,
  0n, 1673305920n, -6871406256n, 6181016400n, -1599918450n
];
const expectedF = [
  -215654376384n, 2991003230160n, -15434991618480n, 39941270612880n,
  -57687835194080n, 48152145201160n, -22598149982720n, 5216091941580n,
  -241079913120n, -75562077360n, -162441020448n, 197111809440n,
  -78740319840n, 8831168840n, 1285566200n, -349499755n
];
if (!eq(E, expectedE)) throw new Error('E coefficient mismatch');
if (!eq(F, expectedF)) throw new Error('F coefficient mismatch');

// A Bezout identity U*E + V*F = 1 in F_23[q], coefficients ascending.
const U = [1n,10n,10n,11n,11n,17n,6n,17n,13n,7n,2n,15n,7n,1n,19n];
const V = [17n,20n,0n,1n,5n,2n,18n,9n,16n,9n,6n,21n];
const modPoly = a => trim(a.map(modn));
const Em = modPoly(E), Fm = modPoly(F);
const lhs = modPoly(add(mul(U, Em), mul(V, Fm)));
if (!eq(lhs, [1n])) throw new Error(`Bezout identity failed: ${lhs}`);
if (Em.length !== 13 || Fm.length !== 16) throw new Error('degree drop modulo 23');

console.log(JSON.stringify({
  mask: 467,
  centroidIndices: [...centroid],
  yAssignment: 'y5=y6=y9=y11=y12=y13=1; y7=y14=y15=y16=y17=0; y8=y10=y18=q',
  E_ascending: E.map(String),
  F_ascending: F.map(String),
  degrees: {E: E.length - 1, F: F.length - 1},
  leadingCoefficientsModulo23: {E: String(Em.at(-1)), F: String(Fm.at(-1))},
  bezoutModulo23: {
    U_ascending: U.map(String),
    V_ascending: V.map(String),
    remainder: lhs.map(String)
  }
}, null, 2));
