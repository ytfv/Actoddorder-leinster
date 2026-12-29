// Exact incidence-space certificate for the radical lemma.
// Usage: node edge_cut_radical_certificate.js [p q]
// With no arguments, checks every even pair 6 <= p,q <= 20.
// This is a reproducibility check of the finite matrix construction;
// the all-length kernel proof is in edge_cut_radical_and_projection.md.

"use strict";

function fail(message) { throw new Error(message); }

function makeEdges(p, q) {
  if (!Number.isInteger(p) || !Number.isInteger(q) ||
      p < 6 || q < 6 || (p & 1) || (q & 1)) {
    fail("p and q must be even integers at least 6");
  }
  const edges = [];
  for (let i = 0; i < p; i++) edges.push([i, (i + 1) % p]);
  const second = [0];
  for (let i = 0; i < q - 1; i++) second.push(p + i);
  for (let i = 0; i < q; i++) {
    edges.push([second[i], second[(i + 1) % q]]);
  }
  return edges;
}

function parity(x) {
  let out = 0;
  while (x !== 0n) {
    out ^= 1;
    x &= x - 1n;
  }
  return out;
}

function rankGF2(inputRows, ncols) {
  const rows = inputRows.slice();
  let rank = 0;
  for (let col = 0; col < ncols; col++) {
    const bit = 1n << BigInt(col);
    let pivot = rank;
    while (pivot < rows.length && (rows[pivot] & bit) === 0n) pivot++;
    if (pivot === rows.length) continue;
    [rows[rank], rows[pivot]] = [rows[pivot], rows[rank]];
    for (let r = 0; r < rows.length; r++) {
      if (r !== rank && (rows[r] & bit) !== 0n) rows[r] ^= rows[rank];
    }
    rank++;
  }
  return rank;
}

function check(p, q) {
  const edges = makeEdges(p, q);
  const m = edges.length;
  const crossings = [];
  const hAdj = Array.from({ length: m }, () => []);

  for (let e = 0; e < m; e++) {
    for (let f = e + 1; f < m; f++) {
      const disjoint =
        edges[e][0] !== edges[f][0] &&
        edges[e][0] !== edges[f][1] &&
        edges[e][1] !== edges[f][0] &&
        edges[e][1] !== edges[f][1];
      if (!disjoint) continue;
      crossings.push([e, f]);
      hAdj[e].push(f);
      hAdj[f].push(e);
    }
  }

  // Construct SS^T directly: each crossing column has two 1s.
  const gram = Array(m).fill(0n);
  for (const [e, f] of crossings) {
    const be = 1n << BigInt(e);
    const bf = 1n << BigInt(f);
    gram[e] ^= be | bf;
    gram[f] ^= be | bf;
  }

  // Check the independently described entries:
  // diagonal 1, off-diagonal 1 exactly for disjoint original edges.
  for (let e = 0; e < m; e++) {
    let expected = 1n << BigInt(e);
    for (let f = 0; f < m; f++) {
      if (f === e) continue;
      const disjoint =
        edges[e][0] !== edges[f][0] &&
        edges[e][0] !== edges[f][1] &&
        edges[e][1] !== edges[f][0] &&
        edges[e][1] !== edges[f][1];
      if (disjoint) expected |= 1n << BigInt(f);
    }
    if (gram[e] !== expected) fail("SS^T entry formula failed");
  }

  // H must be connected.
  const seen = Array(m).fill(false);
  const queue = [0];
  seen[0] = true;
  for (let at = 0; at < queue.length; at++) {
    for (const v of hAdj[queue[at]]) {
      if (!seen[v]) {
        seen[v] = true;
        queue.push(v);
      }
    }
  }
  if (seen.some(x => !x)) fail("independent-edge graph H is disconnected");

  // Verify the two lobe-cycle vectors are in ker(SS^T).
  let chiA = 0n;
  let chiB = 0n;
  for (let e = 0; e < m; e++) {
    if (e < p) chiA |= 1n << BigInt(e);
    else chiB |= 1n << BigInt(e);
  }
  for (let e = 0; e < m; e++) {
    if (parity(gram[e] & chiA) !== 0 ||
        parity(gram[e] & chiB) !== 0) {
      fail("a lobe-cycle vector is not in ker(SS^T)");
    }
  }

  const rank = rankGF2(gram, m);
  if (rank !== m - 2) {
    fail("rank(SS^T) is not m-2");
  }

  // Verify the canonical image a=S^T chi_A=S^T chi_B is nonzero.
  let mixed = 0;
  for (const [e, f] of crossings) {
    const fromA = Number((e < p) !== (f < p));
    const fromB = Number((e >= p) !== (f >= p));
    if (fromA !== fromB) fail("the two lobe indicators have different images");
    mixed += fromA;
  }
  if (mixed !== p * q - 4 || mixed === 0) {
    fail("mixed-crossing image has the wrong size");
  }

  // Check bipartition sizes of the original figure-eight.
  const vertexCount = m - 1;
  const graphAdj = Array.from({ length: vertexCount }, () => []);
  for (const [u, v] of edges) {
    graphAdj[u].push(v);
    graphAdj[v].push(u);
  }
  const color = Array(vertexCount).fill(-1);
  for (let root = 0; root < vertexCount; root++) {
    if (color[root] !== -1) continue;
    color[root] = 0;
    const bfs = [root];
    for (let at = 0; at < bfs.length; at++) {
      const u = bfs[at];
      for (const v of graphAdj[u]) {
        if (color[v] === -1) {
          color[v] = 1 - color[u];
          bfs.push(v);
        } else if (color[v] === color[u]) {
          fail("the original figure-eight is not bipartite");
        }
      }
    }
  }
  const sizes = [
    color.filter(x => x === 0).length,
    color.filter(x => x === 1).length
  ].sort((a, b) => a - b);
  const h = m / 2;
  if (sizes[0] !== h - 1 || sizes[1] !== h) {
    fail("bipartition sizes are not h-1 and h");
  }

  return {
    p, q, m, crossings: crossings.length,
    rankSStranspose: rank,
    nullitySStranspose: m - rank,
    radicalDimension: 1,
    bipartition: sizes,
    HConnected: true,
    mixedCrossings: mixed
  };
}

const args = process.argv.slice(2).map(Number);
if (args.length !== 0 && args.length !== 2) {
  fail("usage: node edge_cut_radical_certificate.js [p q]");
}
if (args.length === 2) {
  console.log(JSON.stringify(check(args[0], args[1])));
} else {
  const results = [];
  for (let p = 6; p <= 20; p += 2) {
    for (let q = 6; q <= 20; q += 2) results.push(check(p, q));
  }
  console.log("PASS: " + results.length + " even figure-eight incidence checks");
  console.log(JSON.stringify(results));
}
