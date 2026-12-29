"use strict";

// Exact GF(2) verifier for the symplectic matching-rank identity.
// Run: node mixed_symplectic_matching_rank.js
// No dependencies. Total-order identities use BigInt bit rows.

function parity(x) {
  let b = 0;
  while (x !== 0n) { b ^= 1; x &= x - 1n; }
  return b;
}

function rankGF2(rows, ncols) {
  const a = rows.slice();
  let r = 0;
  for (let c = 0; c < ncols; c += 1) {
    const bit = 1n << BigInt(c);
    let pivot = r;
    while (pivot < a.length && (a[pivot] & bit) === 0n) pivot += 1;
    if (pivot === a.length) continue;
    [a[r], a[pivot]] = [a[pivot], a[r]];
    for (let i = 0; i < a.length; i += 1) {
      if (i !== r && (a[i] & bit) !== 0n) a[i] ^= a[r];
    }
    r += 1;
  }
  return r;
}

function orderMatrixRows(order) {
  const M = order.length;
  const pos = Array(M);
  order.forEach((label, rank) => { pos[label] = rank; });
  return Array.from({ length: M }, (_, i) => {
    let row = 0n;
    for (let j = 0; j < M; j += 1) {
      const value = i === j ? (pos[i] & 1) : Number(pos[i] < pos[j]);
      if (value) row |= 1n << BigInt(j);
    }
    return row;
  });
}

function applyRows(A, x) {
  return A.reduce((out, row, i) =>
    parity(row & x) ? (out | (1n << BigInt(i))) : out, 0n);
}

// Coordinates on W = 1^perp/<1> in the basis [e_i+e_(M-1)],
// i=0,...,M-3. For y in 1^perp, coordinate i is y_i+y_(M-2).
function inducedOnW(K, M) {
  const n = M - 2;
  const rows = Array(n).fill(0n);
  for (let j = 0; j < n; j += 1) {
    const x = (1n << BigInt(j)) | (1n << BigInt(M - 1));
    const y = applyRows(K, x);
    const pivotBit = (y >> BigInt(M - 2)) & 1n;
    for (let i = 0; i < n; i += 1) {
      const bit = ((y >> BigInt(i)) & 1n) ^ pivotBit;
      if (bit) rows[i] |= 1n << BigInt(j);
    }
  }
  return rows;
}

function multiplyRows(A, B, n) {
  const cols = Array(n).fill(0n);
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      if ((B[i] >> BigInt(j)) & 1n) cols[j] |= 1n << BigInt(i);
    }
  }
  return A.map((row) => {
    let out = 0n;
    for (let j = 0; j < n; j += 1) {
      if (parity(row & cols[j])) out |= 1n << BigInt(j);
    }
    return out;
  });
}

function transposeRows(A, n) {
  const out = Array(n).fill(0n);
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      if ((A[i] >> BigInt(j)) & 1n) out[j] |= 1n << BigInt(i);
    }
  }
  return out;
}

function sameRows(A, B) {
  return A.length === B.length && A.every((row, i) => row === B[i]);
}

function commutatorRank(P, Q, n) {
  const PQ = multiplyRows(P, Q, n);
  const QP = multiplyRows(Q, P, n);
  return rankGF2(PQ.map((row, i) => row ^ QP[i]), n);
}

function verifyOrderOperator(order) {
  const M = order.length;
  const K = orderMatrixRows(order);
  const JplusI = Array.from({ length: M }, (_, i) => {
    let row = 0n;
    for (let j = 0; j < M; j += 1) if (i !== j) row |= 1n << BigInt(j);
    return row;
  });
  const Kt = transposeRows(K, M);
  if (!sameRows(multiplyRows(K, K, M), K)) throw new Error("K^2 != K");
  if (!sameRows(K.map((r, i) => r ^ Kt[i]), JplusI)) throw new Error("K+K^T != J+I");

  const P = inducedOnW(K, M);
  const n = M - 2;
  const IplusP = P.map((r, i) => r ^ (1n << BigInt(i)));
  const S = JplusI.slice(0, n); // symplectic Gram matrix J+I on W
  const lhs = multiplyRows(transposeRows(P, n), S, n);
  const rhs = multiplyRows(S, IplusP, n);
  if (!sameRows(lhs, rhs)) throw new Error("induced adjoint identity failed");
  if (!sameRows(multiplyRows(P, P, n), P)) throw new Error("induced P^2 != P");
  if (rankGF2(P, n) !== n / 2) throw new Error("projection rank is not half-dimensional");
  if (rankGF2(IplusP, n) !== n / 2) throw new Error("complementary rank is not half-dimensional");
}

function matchingComponentCount(M, orderA, shiftA, orderB, shiftB) {
  const parent = Array.from({ length: M }, (_, i) => i);
  function find(x) {
    while (parent[x] !== x) {
      parent[x] = parent[parent[x]];
      x = parent[x];
    }
    return x;
  }
  function unite(x, y) {
    x = find(x); y = find(y);
    if (x !== y) parent[x] = y;
  }
  function addMatching(order, shifted) {
    for (let k = 0; k < M / 2; k += 1) {
      const i = shifted ? (2 * k + 1) % M : 2 * k;
      const j = shifted ? (2 * k + 2) % M : 2 * k + 1;
      unite(order[i], order[j]);
    }
  }
  addMatching(orderA, shiftA);
  addMatching(orderB, shiftB);
  let count = 0;
  for (let i = 0; i < M; i += 1) if (find(i) === i) count += 1;
  return count;
}

function fourKappas(M, A, B) {
  return [
    matchingComponentCount(M, A, 0, B, 0),
    matchingComponentCount(M, A, 0, B, 1),
    matchingComponentCount(M, A, 1, B, 0),
    matchingComponentCount(M, A, 1, B, 1),
  ];
}

function verifyPair(M, orderA, orderB) {
  const n = M - 2;
  const P = inducedOnW(orderMatrixRows(orderA), M);
  const Q = inducedOnW(orderMatrixRows(orderB), M);
  const direct = commutatorRank(P, Q, n);
  const kappas = fourKappas(M, orderA, orderB);
  const predicted = M + 2 - kappas.reduce((a, b) => a + b, 0);
  if (direct !== predicted) {
    throw new Error(JSON.stringify({ M, orderA, orderB, direct, predicted, kappas }));
  }
  return { direct, predicted, kappas };
}

function permutations(n) {
  const out = [];
  const a = Array.from({ length: n }, (_, i) => i);
  function rec(k) {
    if (k === n) { out.push(a.slice()); return; }
    for (let i = k; i < n; i += 1) {
      [a[k], a[i]] = [a[i], a[k]];
      rec(k + 1);
      [a[k], a[i]] = [a[i], a[k]];
    }
  }
  rec(0);
  return out;
}

function exhaustive(M) {
  const ps = permutations(M);
  for (const p of ps) verifyOrderOperator(p);
  const induced = ps.map((p) => inducedOnW(orderMatrixRows(p), M));
  const n = M - 2;
  let checked = 0;
  for (let i = 0; i < ps.length; i += 1) {
    for (let j = 0; j < ps.length; j += 1) {
      const direct = commutatorRank(induced[i], induced[j], n);
      const kappas = fourKappas(M, ps[i], ps[j]);
      const predicted = M + 2 - kappas.reduce((a, b) => a + b, 0);
      if (direct !== predicted) {
        throw new Error(JSON.stringify({ M, orderA: ps[i], orderB: ps[j], direct, predicted, kappas }));
      }
      checked += 1;
    }
  }
  return checked;
}

let seed = 0x73a4b19d;
function nextUInt() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed;
}
function randomInt(limit) { return nextUInt() % limit; }
function randomPermutation(M) {
  const a = Array.from({ length: M }, (_, i) => i);
  for (let i = M - 1; i > 0; i -= 1) {
    const j = randomInt(i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function shuffle(a) {
  for (let i = a.length - 1; i > 0; i -= 1) {
    const j = randomInt(i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// Legal mixed orders: concatenate one arbitrary permutation per original-edge
// block on each lobe. The four root-adjacent corner cells are absent.
function randomEdgeBlockOrders(p, q) {
  const cells = [];
  for (let i = 0; i < p; i += 1) {
    for (let j = 0; j < q; j += 1) {
      if (!((i === 0 || i === p - 1) && (j === 0 || j === q - 1))) cells.push([i, j]);
    }
  }
  const id = new Map(cells.map((cell, k) => [cell.join(","), k]));
  const A = [];
  const B = [];
  for (let i = 0; i < p; i += 1) {
    const block = cells.filter((cell) => cell[0] === i).map((cell) => id.get(cell.join(",")));
    shuffle(block);
    A.push(...block);
  }
  for (let j = 0; j < q; j += 1) {
    const block = cells.filter((cell) => cell[1] === j).map((cell) => id.get(cell.join(",")));
    shuffle(block);
    B.push(...block);
  }
  return [A, B];
}

function run() {
  const results = [];
  for (const M of [4, 6]) results.push({ M, exhaustiveOrderPairs: exhaustive(M) });

  let randomPairs = 0;
  for (const M of [8, 10, 12, 16, 32]) {
    for (let i = 0; i < 300; i += 1) {
      const A = randomPermutation(M), B = randomPermutation(M);
      verifyOrderOperator(A);
      verifyOrderOperator(B);
      verifyPair(M, A, B);
      randomPairs += 1;
    }
  }

  const blockSamples = [];
  for (const [p, q, trials] of [[6, 6, 500], [6, 8, 200], [6, 10, 200], [8, 8, 200]]) {
    const M = p * q - 4;
    const selfCrossings = p * (p - 3) / 2 + q * (q - 3) / 2;
    let minRank = Infinity, maxRank = -Infinity, rejected = 0, rankPassingExample = null;
    for (let i = 0; i < trials; i += 1) {
      const [A, B] = randomEdgeBlockOrders(p, q);
      verifyOrderOperator(A);
      verifyOrderOperator(B);
      const { direct } = verifyPair(M, A, B);
      minRank = Math.min(minRank, direct);
      maxRank = Math.max(maxRank, direct);
      if (direct > selfCrossings) rejected += 1;
      else if (rankPassingExample === null) {
        const detail = verifyPair(M, A, B);
        rankPassingExample = { orderA: A, orderB: B, quotientRank: direct, kappas: detail.kappas };
      }
    }
    blockSamples.push({
      p, q, trials, minQuotientRank: minRank, maxQuotientRank: maxRank,
      rankObstructionHits: rejected, selfCrossingCoordinates: selfCrossings,
      rankPassingExample,
    });
  }

  console.log(JSON.stringify({
    results,
    deterministicRandomOrderPairs: randomPairs,
    legalEdgeBlockSamples: blockSamples,
    status: "PASS",
  }, null, 2));
}

if (require.main === module) run();
module.exports = { verifyPair, inducedOnW, orderMatrixRows, fourKappas, verifyOrderOperator, randomEdgeBlockOrders };
