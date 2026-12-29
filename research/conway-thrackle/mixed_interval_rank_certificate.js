"use strict";

// Exact verifier for Lemma 2 in mixed_defect_quotient_reduction.md.
// No dependencies. All ranks and component computations are over GF(2).

function gf2Rank(rows, ncols) {
  const a = rows.map((row) => row.slice());
  let rank = 0;
  for (let col = 0; col < ncols; col += 1) {
    let pivot = rank;
    while (pivot < a.length && a[pivot][col] === 0) pivot += 1;
    if (pivot === a.length) continue;

    [a[rank], a[pivot]] = [a[pivot], a[rank]];
    for (let i = 0; i < a.length; i += 1) {
      if (i !== rank && a[i][col] === 1) {
        for (let j = col; j < ncols; j += 1) a[i][j] ^= a[rank][j];
      }
    }
    rank += 1;
    if (rank === a.length) break;
  }
  return rank;
}

function componentCount(vertexCount, edges) {
  const parent = Array.from({ length: vertexCount }, (_, i) => i);
  const size = Array(vertexCount).fill(1);

  function find(x) {
    let root = x;
    while (parent[root] !== root) root = parent[root];
    while (parent[x] !== x) {
      const next = parent[x];
      parent[x] = root;
      x = next;
    }
    return root;
  }

  for (const edge of edges) {
    if (!Array.isArray(edge) || edge.length !== 2) {
      throw new TypeError("Each interval edge must be [leftGap, rightGap].");
    }
    const [u, v] = edge;
    if (!Number.isInteger(u) || !Number.isInteger(v) ||
        u < 0 || v < u || v >= vertexCount) {
      throw new RangeError("Invalid interval-gap endpoints: " + edge);
    }
    let a = find(u);
    let b = find(v);
    if (a === b) continue; // Includes loops and already-connected parallel edges.
    if (size[a] < size[b]) [a, b] = [b, a];
    parent[b] = a;
    size[a] += size[b];
  }

  let components = 0;
  for (let i = 0; i < vertexCount; i += 1) {
    if (find(i) === i) components += 1;
  }
  return components;
}

function intervalRow(M, leftGap, rightGap) {
  const row = Array(M).fill(0);
  for (let event = 1; event <= M; event += 1) {
    if (leftGap < event && event <= rightGap) row[event - 1] = 1;
  }
  return row;
}

function verifyFamily(M, edges) {
  const rows = edges.map(([left, right]) => intervalRow(M, left, right));
  const direct = gf2Rank(rows, M);
  const components = componentCount(M + 1, edges);
  const graphRank = M + 1 - components;
  if (direct !== graphRank) {
    throw new Error(
      "Rank mismatch for M=" + M + ", edges=" + JSON.stringify(edges) +
      ": matrix rank " + direct + ", graph rank " + graphRank
    );
  }
  return direct;
}

let exhaustiveCount = 0;
for (const M of [2, 4, 6, 8]) {
  const possible = [];
  for (let left = 0; left <= M; left += 1) {
    for (let right = left + 1; right <= M; right += 1) {
      if ((right - left) % 2 === 0) possible.push([left, right]);
    }
  }

  const familyCount = 2 ** possible.length;
  for (let mask = 0; mask < familyCount; mask += 1) {
    const edges = [];
    for (let bit = 0; bit < possible.length; bit += 1) {
      if (Math.floor(mask / (2 ** bit)) % 2 === 1) {
        edges.push(possible[bit]);
      }
    }
    verifyFamily(M, edges);
  }
  exhaustiveCount += familyCount;
  process.stdout.write(
    "M=" + M + ": exhaustively checked " + familyCount +
    " families of distinct nonempty even intervals.\n"
  );
}

// Deterministic pseudo-random checks exercise duplicates, empty intervals
// (loops in the gap multigraph), arbitrary interval parities, and larger M.
let seed = 0x6d2b79f5;
function nextUInt() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed;
}
function randomInt(limit) {
  return nextUInt() % limit;
}

let randomCount = 0;
for (const M of [2, 4, 8, 16, 32, 64]) {
  for (let trial = 0; trial < 500; trial += 1) {
    const edges = [];
    const edgeCount = randomInt(3 * M + 1);
    for (let j = 0; j < edgeCount; j += 1) {
      const left = randomInt(M + 1);
      const right = left + randomInt(M - left + 1);
      // On alternating trials, keep only even-length intervals.
      const adjusted = (trial % 2 === 0 && (right - left) % 2 === 1)
        ? (right === M ? right - 1 : right + 1)
        : right;
      edges.push([left, adjusted]);
    }
    verifyFamily(M, edges);
    randomCount += 1;
  }
}

process.stdout.write(
  "Passed " + exhaustiveCount + " exhaustive families and " +
  randomCount + " deterministic random multigraph families.\n"
);
process.stdout.write("All interval-rank identities verified.\n");
