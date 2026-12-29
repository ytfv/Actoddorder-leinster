// Exact exclusion of the unresolved M=4 mask J=11967.
// Run: node degree20_m4_J11967_p19_two_digit_exclusion_20261229.js
// No external packages. All finite-field calculations are exact.

"use strict";

const P = 19;
const M = 4;
const J = 11967;
const ZERO = [0, 0];
const ONE = [1, 0];

function mod(x) { return ((x % P) + P) % P; }
function choose(n, k) {
  if (k < 0 || k > n) return 0;
  let r = 1;
  for (let i = 1; i <= k; i++) r = r * (n - i + 1) / i;
  return Math.round(r);
}
function fadd(x, y) { return [mod(x[0] + y[0]), mod(x[1] + y[1])]; }
function fscale(x, c) { return [mod(x[0] * c), mod(x[1] * c)]; }
function fmul(x, y) {
  // F_19[u]/(u^2 - 2): (a+bu)(c+du)=(ac+2bd)+(ad+bc)u.
  return [mod(x[0] * y[0] + 2 * x[1] * y[1]),
          mod(x[0] * y[1] + x[1] * y[0])];
}
function fpow(x, n) {
  let r = ONE.slice();
  while (n > 0) {
    if (n & 1) r = fmul(r, x);
    x = fmul(x, x);
    n >>= 1;
  }
  return r;
}
function finv19(x) {
  x = mod(x);
  if (x === 0) throw new Error("division by zero in F_19");
  let y = 1;
  while (mod(x * y) !== 1) y++;
  return y;
}
function feq(x, y) { return x[0] === y[0] && x[1] === y[1]; }
function fzero(x) { return x[0] === 0 && x[1] === 0; }

const marked = [];
const free = [];
for (let i = M; i <= 18; i++) {
  if ((J >> (i - M)) & 1) marked.push(i);
  else free.push(i);
}
if (JSON.stringify(marked) !== JSON.stringify([4, 5, 6, 7, 8, 9, 11, 13, 14, 15, 17]))
  throw new Error("unexpected centroid-mask decoding");
if (JSON.stringify(free) !== JSON.stringify([10, 12, 16, 18]))
  throw new Error("unexpected free-index decoding");

// The p=19 baseline: marked witnesses are exactly 1; free witnesses are 0.
const B = Array(21).fill(0);
B[20] = 1;
B[19] = 18; // b_19=-1
for (let i = 18; i >= M; i--) {
  if (!((J >> (i - M)) & 1)) {
    B[i] = 0;
    continue;
  }
  let s = 0;
  for (let j = i + 1; j <= 20; j++)
    s += choose(20 - i, j - i) * B[j];
  B[i] = mod(-s);
}
const expectedB = [3, 4, 7, 16, 6, 8, 0, 13, 0, 16, 4, 3, 0, 2, 0];
if (JSON.stringify(B.slice(4, 19)) !== JSON.stringify(expectedB))
  throw new Error("baseline coefficient replay mismatch");
let E0 = mod(-1);
for (let i = M; i <= 18; i++) {
  if (choose(20, i) % 19 !== 0 || choose(20, i) % 361 === 0)
    throw new Error("unexpected 19-adic binomial valuation");
  E0 = mod(E0 + mod(choose(20, i) / 19) * B[i]);
}
if (E0 !== 0 || B[4] !== 3 || B[5] !== 4)
  throw new Error("p19 baseline E=0 check failed");

// Differentiate the descending recurrence with respect to each free y_i.
// W_i is the effective coefficient of b_i in E after marked lower rows.
const W = Array(21).fill(0);
const L = {};
for (let i = M; i <= 18; i++) {
  let wi = mod(choose(20, i) / 19);
  for (let j = M; j < i; j++)
    if ((J >> (j - M)) & 1)
      wi = mod(wi - W[j] * choose(20 - j, i - j));
  W[i] = wi;
  if (!((J >> (i - M)) & 1))
    L[i] = mod(-(20 - i) * wi * B[i + 1]);
}
if (JSON.stringify(free.map(i => L[i])) !== JSON.stringify([18, 10, 16, 14]))
  throw new Error("linear E_1 coefficients mismatch");
if (JSON.stringify(free.map(i => W[i])) !== JSON.stringify([6, 2, 17, 7]))
  throw new Error("effective-weight replay mismatch");

// The 15th roots of unity all lie in F_19^2 since 15 | (19^2 - 1).
// Enumerate F_19[u]/(u^2 - 2); 2 is a nonsquare modulo 19.
let squareRoot2 = false;
for (let a = 0; a < P; a++) if (mod(a * a) === 2) squareRoot2 = true;
if (squareRoot2) throw new Error("u^2-2 is not irreducible");
const roots = [];
for (let a = 0; a < P; a++) for (let b = 0; b < P; b++) {
  const x = [a, b];
  if (feq(fpow(x, 15), ONE)) roots.push(x);
}
if (roots.length !== 15 || mod(15) === 0)
  throw new Error("did not enumerate 15 simple roots of z^15-1");
const choices = [ZERO, ...roots];

// For g=f/X^4, q^15=19*A_4*b_4/20 gives
// G(z,q)=1-z^15+q*(z^16/20+(A_5*b_5)/(A_4*b_4)*z)+O(q^2).
// Thus z(q)=alpha+kappa*alpha^2*q+O(q^2).
const A4 = mod(choose(20, 4) / 19);
const A5 = mod(choose(20, 5) / 19);
const ratio = mod(A5 * B[5] * finv19(A4 * B[4]));
const kappa = mod((ratio + finv19(20)) * finv19(15));
if (A4 !== 8 || A5 !== 18 || ratio !== 3 || kappa !== 18)
  throw new Error("root correction coefficient mismatch");

// Truncated formal series over F_19^2, modulo q^3.
function seriesAdd(a, b) {
  return [fadd(a[0], b[0]), fadd(a[1], b[1]), fadd(a[2], b[2])];
}
function seriesNeg(a) { return a.map(x => [mod(-x[0]), mod(-x[1])]); }
function seriesScale(a, c) { return a.map(x => fscale(x, c)); }
function seriesMul(a, b) {
  const out = [ZERO.slice(), ZERO.slice(), ZERO.slice()];
  for (let i = 0; i <= 2; i++)
    for (let j = 0; j + i <= 2; j++)
      out[i + j] = fadd(out[i + j], fmul(a[i], b[j]));
  return out;
}
function seriesPow(a, n) {
  let r = [ONE.slice(), ZERO.slice(), ZERO.slice()];
  while (n-- > 0) r = seriesMul(r, a);
  return r;
}
function evaluateE2(phaseByIndex) {
  const Y = {};
  for (let i = M; i <= 18; i++) {
    if ((J >> (i - M)) & 1) {
      Y[i] = [ONE.slice(), ZERO.slice(), ZERO.slice()];
    } else {
      const alpha = phaseByIndex[i] || ZERO;
      if (fzero(alpha)) {
        // The zero phase is the exact root y_i=0: the Newton polygon has
        // no additional nonzero root of depth greater than 1/15.
        Y[i] = [ZERO.slice(), ZERO.slice(), ZERO.slice()];
      } else {
        Y[i] = [ZERO.slice(), alpha.slice(),
                fscale(fmul(alpha, alpha), kappa)];
      }
    }
  }
  const coeff = {};
  coeff[20] = [ONE.slice(), ZERO.slice(), ZERO.slice()];
  coeff[19] = [[18, 0], ZERO.slice(), ZERO.slice()];
  for (let i = 18; i >= M; i--) {
    let sum = [ZERO.slice(), ZERO.slice(), ZERO.slice()];
    for (let j = i + 1; j <= 20; j++) {
      const term = seriesScale(seriesMul(coeff[j], seriesPow(Y[i], j - i)),
                               choose(20 - i, j - i));
      sum = seriesAdd(sum, term);
    }
    coeff[i] = seriesNeg(sum);
  }
  let E = [[18, 0], ZERO.slice(), ZERO.slice()];
  for (let i = M; i <= 18; i++)
    E = seriesAdd(E, seriesScale(coeff[i], choose(20, i) / 19));
  return E; // [E_0,E_1,E_2] in F_19^2
}

// Exhaust all 16^4 assignments: each free y_i is 0 or one of the 15
// simple nonzero root phases. Apply E_1 first, then E_2.
let e1Count = 0;
let e2Survivors = [];
let directGradientChecks = 0;
function walk(position, phases) {
  if (position < free.length) {
    const i = free[position];
    for (const alpha of choices) {
      phases[i] = alpha;
      walk(position + 1, phases);
    }
    delete phases[i];
    return;
  }
  let linear = ZERO.slice();
  for (const i of free)
    linear = fadd(linear, fscale(phases[i], L[i]));
  if (fzero(linear)) {
    e1Count++;
    const E = evaluateE2(phases);
    if (!fzero(E[0])) throw new Error("constant E coefficient changed");
    if (!fzero(E[1])) throw new Error("E_1 disagrees with gradient");
    if (fzero(E[2]))
      e2Survivors.push(free.map(i => phases[i]));
  }
}
walk(0, {});

// Independently check the four entries of the gradient by substituting
// one nonzero phase at a time into the full q-series recurrence.
for (let k = 0; k < free.length; k++) {
  const phases = {};
  phases[free[k]] = ONE.slice();
  const E = evaluateE2(phases);
  if (!feq(E[1], [L[free[k]], 0]))
    throw new Error("direct q-series gradient check failed at index " + free[k]);
  directGradientChecks++;
}
if (e1Count !== 181) throw new Error("unexpected E_1 solution count " + e1Count);
if (e2Survivors.length !== 1) throw new Error("unexpected E_2 survivor count " + e2Survivors.length);
if (!e2Survivors[0].every(fzero)) throw new Error("remaining branch is not all zero");

// In the remaining branch every free witness is exactly 0 and every marked
// witness exactly 1. Recompute E over Z, not merely modulo 19.
function chooseBig(n, k) {
  let r = 1n;
  for (let i = 1; i <= k; i++) r = r * BigInt(n - i + 1) / BigInt(i);
  return r;
}
const exactB = Array(21).fill(0n);
exactB[20] = 1n;
exactB[19] = -1n;
for (let i = 18; i >= M; i--) {
  const yi = ((J >> (i - M)) & 1) ? 1n : 0n;
  let s = 0n;
  for (let j = i + 1; j <= 20; j++)
    s += chooseBig(20 - i, j - i) * exactB[j] * (yi ** BigInt(j - i));
  exactB[i] = -s;
}
let exactE = -1n;
for (let i = M; i <= 18; i++)
  exactE += (chooseBig(20, i) / 19n) * exactB[i];
if (exactE !== 10697931190n) throw new Error("exact all-zero E mismatch");
const exactCoeffs = exactB.slice(4).map(String);
const expectedExact = [
  "104192203", "-38555803", "12577475", "-3457091", "735439",
  "-97120", "0", "2312", "0", "-155", "61", "-16", "0",
  "2", "0", "-1", "1"
];
if (JSON.stringify(exactCoeffs) !== JSON.stringify(expectedExact))
  throw new Error("exact coefficient replay mismatch");

console.log(JSON.stringify({
  mask: J,
  marked,
  free,
  baselineB4toB18: B.slice(4, 19),
  effectiveWeights: Object.fromEntries(free.map(i => [i, W[i]])),
  E1Gradient: L,
  finiteField: "F_19[u]/(u^2-2)",
  phaseCount: roots.length,
  assignments: choices.length ** free.length,
  E1Solutions: e1Count,
  E2Survivors: e2Survivors.map(xs => xs.map(x => x.slice())),
  exactAllZeroE: exactE.toString(),
  exactB4toB20: exactCoeffs,
  directGradientChecks,
  status: "mask excluded"
}, null, 2));
