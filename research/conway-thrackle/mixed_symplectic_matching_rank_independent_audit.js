"use strict";

// Independent small-integer GF(2) implementation of the matching rank audit.
// Deliberately does not import mixed_symplectic_matching_rank.js.
// Run: node mixed_symplectic_matching_rank_independent_audit.js

function rankGF2(M) {
  const a = M.map((r) => r.slice());
  const nr = a.length, nc = a[0]?.length ?? 0;
  let rank = 0;
  for (let c = 0; c < nc; c++) {
    let pivot = rank;
    while (pivot < nr && !a[pivot][c]) pivot++;
    if (pivot === nr) continue;
    [a[pivot], a[rank]] = [a[rank], a[pivot]];
    for (let i = 0; i < nr; i++) {
      if (i !== rank && a[i][c]) {
        for (let j = c; j < nc; j++) a[i][j] ^= a[rank][j];
      }
    }
    rank++;
  }
  return rank;
}

function orderMatrix(order) {
  const M = order.length, pos = [];
  order.forEach((x, i) => { pos[x] = i; });
  return Array.from({ length: M }, (_, i) =>
    Array.from({ length: M }, (_, j) =>
      i === j ? (pos[i] & 1) : Number(pos[i] < pos[j])));
}

function inducedOnSymplecticQuotient(K) {
  const M = K.length, n = M - 2, columns = [];
  for (let j = 0; j < n; j++) {
    const x = Array(M).fill(0);
    x[j] = 1;
    x[M - 1] = 1; // basis vector e_j + e_(M-1) in 1-perp
    const y = Array(M).fill(0);
    for (let i = 0; i < M; i++) {
      for (let k = 0; k < M; k++) y[i] ^= K[i][k] & x[k];
    }
    const pivot = y[M - 2];
    columns.push(Array.from({ length: n }, (_, i) => y[i] ^ pivot));
  }
  return Array.from({ length: n }, (_, i) =>
    Array.from({ length: n }, (_, j) => columns[j][i]));
}

function multiply(A, B) {
  return A.map((row) => B[0].map((_, j) =>
    row.reduce((sum, x, k) => sum ^ (x & B[k][j]), 0)));
}

function commutatorRank(A, B) {
  const AB = multiply(A, B), BA = multiply(B, A);
  return rankGF2(AB.map((row, i) => row.map((x, j) => x ^ BA[i][j])));
}

function matchingUnionComponents(M, orderA, shiftA, orderB, shiftB) {
  const parent = Array.from({ length: M }, (_, i) => i);
  function find(x) {
    if (parent[x] !== x) parent[x] = find(parent[x]);
    return parent[x];
  }
  function join(x, y) {
    x = find(x); y = find(y);
    if (x !== y) parent[x] = y;
  }
  for (const [order, shift] of [[orderA, shiftA], [orderB, shiftB]]) {
    for (let k = 0; k < M / 2; k++) {
      const i = shift ? (2 * k + 1) % M : 2 * k;
      const j = shift ? (2 * k + 2) % M : 2 * k + 1;
      join(order[i], order[j]);
    }
  }
  return new Set(parent.map((_, i) => find(i))).size;
}

function fourKappas(M, A, B) {
  return [
    matchingUnionComponents(M, A, 0, B, 0),
    matchingUnionComponents(M, A, 0, B, 1),
    matchingUnionComponents(M, A, 1, B, 0),
    matchingUnionComponents(M, A, 1, B, 1),
  ];
}

function verifyPair(M, A, B) {
  const P = inducedOnSymplecticQuotient(orderMatrix(A));
  const Q = inducedOnSymplecticQuotient(orderMatrix(B));
  const directRank = commutatorRank(P, Q);
  const kappa = fourKappas(M, A, B);
  const formulaRank = M + 2 - kappa.reduce((x, y) => x + y, 0);
  if (directRank !== formulaRank) {
    throw new Error(JSON.stringify({ M, directRank, formulaRank, kappa, A, B }));
  }
  return { rank: directRank, kappa };
}

function permutations(xs) {
  if (xs.length < 2) return [xs.slice()];
  const out = [];
  for (let i = 0; i < xs.length; i++) {
    const rest = xs.slice();
    const [x] = rest.splice(i, 1);
    for (const p of permutations(rest)) out.push([x, ...p]);
  }
  return out;
}

function exhaustive(M) {
  const ps = permutations(Array.from({ length: M }, (_, i) => i));
  let checked = 0;
  for (const A of ps) for (const B of ps) {
    verifyPair(M, A, B);
    checked++;
  }
  return checked;
}

let seed = 0x73a4b19d;
function nextUInt() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed;
}
function shuffle(xs) {
  for (let i = xs.length - 1; i > 0; i--) {
    const j = nextUInt() % (i + 1);
    [xs[i], xs[j]] = [xs[j], xs[i]];
  }
  return xs;
}

function randomEdgeBlockOrders(p, q) {
  const cells = [];
  for (let i = 0; i < p; i++) {
    for (let j = 0; j < q; j++) {
      if (!((i === 0 || i === p - 1) && (j === 0 || j === q - 1))) {
        cells.push([i, j]);
      }
    }
  }
  const id = new Map(cells.map((x, i) => [x.join(","), i]));
  const A = [], B = [];
  for (let i = 0; i < p; i++) {
    A.push(...shuffle(cells.filter(x => x[0] === i).map(x => id.get(x.join(",")))));
  }
  for (let j = 0; j < q; j++) {
    B.push(...shuffle(cells.filter(x => x[1] === j).map(x => id.get(x.join(",")))));
  }
  return [A, B];
}

function run() {
  const exhaustiveCounts = {
    M4: exhaustive(4),
    M6: exhaustive(6),
  };
  let randomPairs = 0;
  for (const M of [8, 10, 12, 16, 32]) {
    for (let t = 0; t < 300; t++) {
      const A = shuffle(Array.from({ length: M }, (_, i) => i));
      const B = shuffle(Array.from({ length: M }, (_, i) => i));
      verifyPair(M, A, B);
      randomPairs++;
    }
  }

  const samples = [];
  for (const [p, q, trials] of [[6, 6, 500], [6, 8, 200], [6, 10, 200], [8, 8, 200]]) {
    const M = p * q - 4;
    const availableSelfCoordinates = p * (p - 3) / 2 + q * (q - 3) / 2;
    let rejected = 0, minRank = Infinity, maxRank = -Infinity, passingExample = null;
    for (let t = 0; t < trials; t++) {
      const [A, B] = randomEdgeBlockOrders(p, q);
      const result = verifyPair(M, A, B);
      minRank = Math.min(minRank, result.rank);
      maxRank = Math.max(maxRank, result.rank);
      if (result.rank > availableSelfCoordinates) rejected++;
      else if (passingExample === null) {
        passingExample = {
          quotientRank: result.rank,
          availableSelfCoordinates,
          kappas: result.kappa,
          firstLobeOrder: A,
          secondLobeOrder: B,
        };
      }
    }
    samples.push({ p, q, trials, minRank, maxRank, rejected, availableSelfCoordinates, passingExample });
  }
  console.log(JSON.stringify({ exhaustiveCounts, randomPairs, samples, status: "PASS" }, null, 2));
}

if (require.main === module) run();
