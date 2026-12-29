"use strict";

// Exact diagonal-completion checker for the rooted interlacement criterion.
//
// Input word format: each crossing label 0,...,n-1 occurs exactly twice.
// Input mixed vector: a[i]=1 exactly for crossings with one endpoint in
// each lobe.  The routine derives the only possible D (if it exists) from A.
//
// CLI:
//   node diagonal_completion_unique.js --self-test
//   node diagonal_completion_unique.js --connectivity 6 8
//   node diagonal_completion_unique.js --check word.json
//
// word.json:
//   { "word": [0,1,0,2,1,2], "mixed": [0,1,0] }

function fail(message) {
  return { ok: false, reason: message };
}

function parity(x) {
  let p = 0;
  while (x) {
    p ^= (x & 1);
    x >>>= 1;
  }
  return p;
}

function validateMatrix(A, a) {
  if (!Array.isArray(A) || !Array.isArray(a) || A.length !== a.length) {
    throw new Error("A and a must be arrays of the same dimension");
  }
  const n = A.length;
  for (let i = 0; i < n; i++) {
    if (!Array.isArray(A[i]) || A[i].length !== n) {
      throw new Error("A must be square");
    }
    if (A[i][i] !== 0) throw new Error("A must have zero diagonal");
    if (a[i] !== 0 && a[i] !== 1) throw new Error("a must be binary");
    for (let j = 0; j < n; j++) {
      if (A[i][j] !== 0 && A[i][j] !== 1) {
        throw new Error("A must be binary");
      }
      if (A[i][j] !== A[j][i]) {
        throw new Error("A must be symmetric");
      }
    }
  }
}

function interlacementFromWord(word, n) {
  if (!Array.isArray(word)) throw new Error("word must be an array");
  const occurrences = Array.from({ length: n }, () => []);
  for (let t = 0; t < word.length; t++) {
    const x = word[t];
    if (!Number.isInteger(x) || x < 0 || x >= n) {
      throw new Error("word contains an out-of-range crossing label");
    }
    occurrences[x].push(t);
  }
  for (let i = 0; i < n; i++) {
    if (occurrences[i].length !== 2) {
      throw new Error("each crossing label must occur exactly twice");
    }
  }
  const A = Array.from({ length: n }, () => Array(n).fill(0));
  for (let i = 0; i < n; i++) {
    const [i0, i1] = occurrences[i];
    for (let j = i + 1; j < n; j++) {
      const [j0, j1] = occurrences[j];
      const interlaces =
        (i0 < j0 && j0 < i1 && i1 < j1) ||
        (j0 < i0 && i0 < j1 && j1 < i1);
      A[i][j] = A[j][i] = Number(interlaces);
    }
  }
  return A;
}

function commonNeighbourParity(A, i, j) {
  let value = 0;
  for (let k = 0; k < A.length; k++) {
    value ^= (A[i][k] & A[j][k]);
  }
  return value;
}

function multiplyVector(A, x) {
  const out = Array(A.length).fill(0);
  for (let i = 0; i < A.length; i++) {
    let value = 0;
    for (let j = 0; j < A.length; j++) value ^= A[i][j] & x[j];
    out[i] = value;
  }
  return out;
}

function verifyIdempotence(A, d) {
  const n = A.length;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      let lhs = 0;
      for (let k = 0; k < n; k++) {
        const bik = A[i][k] ^ (i === k ? d[i] : 0);
        const bkj = A[k][j] ^ (k === j ? d[k] : 0);
        lhs ^= bik & bkj;
      }
      const rhs = A[i][j] ^ (i === j ? d[i] : 0);
      if (lhs !== rhs) return false;
    }
  }
  return true;
}

/**
 * For connected interlacement graph G(A), find the at-most-one diagonal D
 * satisfying B^2=B and Ba=0.  Returns a certificate or a precise failure.
 */
function completeDiagonal(A, a) {
  validateMatrix(A, a);
  const n = A.length;
  if (n === 0) return fail("empty crossing set");
  if (!a.some((x) => x === 1)) return fail("a must be nonzero");

  // The diagonal equations of B^2=B force every interlacement degree even.
  for (let i = 0; i < n; i++) {
    let degreeParity = 0;
    for (let j = 0; j < n; j++) degreeParity ^= A[i][j];
    if (degreeParity !== 0) return fail("Gauss-even condition fails");
  }

  // Along each edge ij of G(A), idempotence forces
  // d_i + d_j = 1 + |N(i) cap N(j)| (mod 2).
  // Nonedges must have an even number of common neighbours.
  const d = Array(n).fill(-1);
  const component = Array(n).fill(-1);
  let componentCount = 0;

  for (let root = 0; root < n; root++) {
    if (d[root] !== -1) continue;
    d[root] = 0;
    component[root] = componentCount;
    const queue = [root];
    for (let head = 0; head < queue.length; head++) {
      const i = queue[head];
      for (let j = 0; j < n; j++) {
        if (i === j) continue;
        const common = commonNeighbourParity(A, i, j);
        if (A[i][j] === 0) {
          if (common !== 0) {
            return fail("a noninterlacing pair has an odd number of common neighbours");
          }
          continue;
        }
        const delta = 1 ^ common;
        const wanted = d[i] ^ delta;
        if (d[j] === -1) {
          d[j] = wanted;
          component[j] = componentCount;
          queue.push(j);
        } else if (d[j] !== wanted) {
          return fail("diagonal parity constraints are inconsistent");
        }
      }
    }
    componentCount++;
  }

  // The figure-eight theorem below proves this graph is connected.  Keeping
  // the runtime check makes the tool safe on inputs outside that theorem.
  if (componentCount !== 1) {
    return fail("interlacement graph is disconnected; figure-eight uniqueness theorem does not apply");
  }

  // The two idempotent diagonals are d and d+1.  Exactly one can kill a
  // nonzero a.  Determine which global flip is required.
  const baseB_a = multiplyVector(A, a).map((x, i) => x ^ (d[i] & a[i]));
  let flip = null;
  for (let i = 0; i < n; i++) {
    if (a[i] === 0) {
      if (baseB_a[i] !== 0) return fail("Ba cannot vanish on a non-mixed crossing");
    } else if (flip === null) {
      flip = baseB_a[i];
    } else if (baseB_a[i] !== flip) {
      return fail("Ba cannot be corrected by a global diagonal flip");
    }
  }
  if (flip === 1) {
    for (let i = 0; i < n; i++) d[i] ^= 1;
  }

  const finalBa = multiplyVector(A, a).map((x, i) => x ^ (d[i] & a[i]));
  if (finalBa.some((x) => x !== 0)) {
    return fail("internal error: derived diagonal does not satisfy Ba=0");
  }
  if (!verifyIdempotence(A, d)) {
    return fail("internal error: derived diagonal does not satisfy B^2=B");
  }

  return {
    ok: true,
    diagonal: d,
    components: componentCount,
    idempotentDiagonals: 2,
    rootedDiagonalCompletions: 1,
    rootParity: parity(a),
  };
}

// The interlacement graph on mixed labels contains the strict product-order
// comparability graph on S=[p]x[q] minus the four root-adjacent corners.
function mixedComparabilityConnectivity(p, q) {
  if (!Number.isInteger(p) || !Number.isInteger(q) || p < 6 || q < 6 ||
      p % 2 !== 0 || q % 2 !== 0) {
    throw new Error("p and q must be even integers at least 6");
  }
  const cells = [];
  const index = new Map();
  for (let i = 0; i < p; i++) {
    for (let j = 0; j < q; j++) {
      if ((i === 0 || i === p - 1) && (j === 0 || j === q - 1)) continue;
      index.set(i + "," + j, cells.length);
      cells.push([i, j]);
    }
  }
  const adj = cells.map(() => []);
  let guaranteedEdges = 0;
  for (let u = 0; u < cells.length; u++) {
    const [i, j] = cells[u];
    for (let v = u + 1; v < cells.length; v++) {
      const [k, l] = cells[v];
      if ((i < k && j < l) || (i > k && j > l)) {
        adj[u].push(v);
        adj[v].push(u);
        guaranteedEdges++;
      }
    }
  }
  const root = index.get("1,1");
  const seen = new Set([root]);
  const queue = [root];
  for (let head = 0; head < queue.length; head++) {
    for (const v of adj[queue[head]]) {
      if (!seen.has(v)) {
        seen.add(v);
        queue.push(v);
      }
    }
  }
  if (seen.size !== cells.length) {
    return { ok: false, cells: cells.length, reached: seen.size };
  }
  const selfA = p * (p - 3) / 2;
  const selfB = q * (q - 3) / 2;
  return {
    ok: true,
    mixedVertices: cells.length,
    guaranteedMixedInterlacements: guaranteedEdges,
    selfAVerticesAttached: selfA,
    selfBVerticesAttached: selfB,
    totalCrossingVertices: cells.length + selfA + selfB,
    anchor: [1, 1],
  };
}

function selfTest() {
  // K_7 has an idempotent adjacency matrix A=J+I over F_2.
  // For an even nonzero a, D=I is the unique rooted completion (B=J).
  const n = 7;
  const A = Array.from({ length: n }, (_, i) =>
    Array.from({ length: n }, (_, j) => Number(i !== j)));
  const a = [1, 1, 0, 0, 0, 0, 0];
  const result = completeDiagonal(A, a);
  if (!result.ok) throw new Error("K7 self-test failed: " + result.reason);
  if (result.diagonal.some((x) => x !== 1)) {
    throw new Error("K7 self-test returned the wrong diagonal");
  }
  if (!verifyIdempotence(A, result.diagonal)) {
    throw new Error("K7 self-test failed direct B^2=B verification");
  }
  for (const [p, q] of [[6, 6], [6, 8], [8, 12], [12, 12], [20, 22]]) {
    const c = mixedComparabilityConnectivity(p, q);
    if (!c.ok) throw new Error("mixed connectivity failed at " + p + "," + q);
  }
  return { ok: true, test: "K7 diagonal propagation plus five even grid-connectivity cases" };
}

function main(argv) {
  const [mode, ...rest] = argv;
  if (mode === "--self-test") {
    process.stdout.write(JSON.stringify(selfTest(), null, 2) + "\n");
    return;
  }
  if (mode === "--connectivity") {
    const [p, q] = rest.map(Number);
    process.stdout.write(JSON.stringify(mixedComparabilityConnectivity(p, q), null, 2) + "\n");
    return;
  }
  if (mode === "--check") {
    const fs = require("fs");
    const input = JSON.parse(fs.readFileSync(rest[0], "utf8"));
    const word = input.word;
    const a = input.mixed;
    const A = interlacementFromWord(word, a.length);
    process.stdout.write(JSON.stringify(completeDiagonal(A, a), null, 2) + "\n");
    return;
  }
  throw new Error("usage: --self-test | --connectivity p q | --check word.json");
}

if (typeof module !== "undefined") {
  module.exports = {
    interlacementFromWord,
    completeDiagonal,
    mixedComparabilityConnectivity,
    verifyIdempotence,
  };
}
if (typeof require !== "undefined" && require.main === module) {
  main(process.argv.slice(2));
}
