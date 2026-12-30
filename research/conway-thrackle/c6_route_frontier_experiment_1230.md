# C6 fixed-pattern face-route strengthening (30 December 2026)

**Status:** exact necessary constraints and bounded solver experiments, no new complete frontier exclusion. A satisfiable relaxation is not a thrackle.

## Soundness

A hypothetical figure-eight containing C6 restricts to one of the 16 signed planar C6 crossing patterns. The census in `c6_route_strengthening.js` enumerates 6^6 orders, tests Gauss parity and direct sphere face count for all surviving signs, and confirms the total 16. The duplicated root at the end of the C6 word adds a harmless tiny loop in the root sector for the face-count test.

Fix a pattern. The planarization of A=C6 has 11 face disks; each original A edge splits into four segments. The two B arcs at the root enter the same face, uniquely determined by the fixed root rotation [A0,A5,B0,Bend]. Every B edge crosses 6 A edges, except the two root-incident edges crossing 4; hence all B vertices are in the root checkerboard color. A B edge traces an oriented rainbow walk in the A dual graph through exactly these colors of segment, crossing each once; the traversed segment determines the crossing sign relative to A orientation. The core theorem forces at least one of its traversed segments to be interior (segment 1 or 2, zero-indexed). A simple arc cannot have two proper face chords with alternately ordered endpoints on the disk boundary, so such routes are omitted. For a root tip, the root point is itself on the face boundary, so its terminal arc is also a proper chord.

A route selector fixes all relative orders of that B edge's A-crossings, all mixed crossing signs, and all comparisons of the crossings with the three A-self crossings on each A edge. It also fixes the endpoint face of each incident B vertex, and adjacent B edges must agree. One-hot route selectors are encoded with sequential at-most-one.

For two B routes, the only unknown relative boundary positions for their proper chords in an A face are the order of their crossing points on shared A segments. There are at most 6 such order bits; opposite face darts reverse the order. Enumerate all bit choices. Independent B edges may have at most one compulsory proper-chord crossing across all A faces; if every bit choice forces two or more, discard that pair. For adjacent B edges the terminal halves through their shared vertex combine to a proper chord and cannot meet any of their other proper fragments; the whole two-edge path is simple. Thus adjacent pairs must admit a bit choice with zero alternating chord pairs. The wrap pair of root tips shares a boundary point: ignore crossings of the two chords at that endpoint, and do not join it into an interior chord. Free terminal arcs are otherwise ignored, so this compatibility is necessary but not sufficient.

The additional constraints use only actual plane topology and can safely be conjoined with the exact four-strand model. They do not assert that a compatible family of routes can be realized simultaneously.

Ordinary route counts after individual simplicity/root-color/core filters, by signed pattern index 0..15:
`288, 678, 300, 462, 678, 288, 462, 300, 462, 300, 372, 312, 300, 462, 312, 372`.
For pattern 0, 6,306 of 82,944 ordered ordinary route pairs satisfy adjacency compatibility; for pattern 3, 9,924 of 213,444. But the adjacency-only route graph admits closed tip-to-tip chains of each tested even length 6,8,...,18 in all 16 patterns. It is not a proof.

## Additional generic constraints

`frontier_extra_constraints.js` adds at least two simultaneous core-to-core crossings, via the independent rank proof in `core_cut_rank_and_unhit_labels.md`; and extends the exact no-removal clause to 3-edge paths whose starting or ending vertex is the common root, but not those with the root internal. In such paths, outside edges incident to either retained endpoint require zero retained intersections, others require exactly one. This is valid assuming minimum counterexample, including total length 24 because lower totals are excluded in the cited literature. It is not safe for arbitrary longer counterexamples without that assumption.

Reproduce native SAT runs from this directory (needs libz3.so.4; no certificate output):

```sh
node c6_route_strengthening.js dimacs 6 3 minimal | python frontier_native_z3_cnf.py 10000
node c6_route_strengthening.js dimacs 18 3 minimal | python frontier_native_z3_cnf.py 180000
node frontier_extra_constraints.js dimacs 12 12 minimal | python frontier_native_z3_cnf.py 120000
```

The full model uses all four-strand restrictions. To reproduce the temporary relaxation, copy `four_strand_compact_sat.js`, insert `if(S.filter(x=>x>=p).length>2)continue;` immediately after `let S=[e,f,g,h],num=0;` in its four-strand loop, require that copy from the route script, and run the same command. Replace 2 by 3 for the other relaxation. These are strictly weaker formulae; their SAT results do not imply planarity.

## Experiments (actual native Z3)

- Known C6+C6, pattern 0, preliminary route model: UNSAT, 7,519 variables / 111,723 clauses, 0.435s solve.
- Known C6+C6, pattern 3, strengthened adjacency model: UNSAT, 10,063 variables / 149,793 clauses, 0.333s.
- Frontier C6+C18, pattern 3, preliminary full route model: 177,209 variables / 2,377,958 clauses, timed out at 180.26s (135,001 conflicts, no verdict).
- Frontier C6+C18, pattern 3, retain only four-strand tests with at most two B edges: SAT, 72,232 variables / 924,769 clauses, 4.17s. This is a relaxation, not a thrackle.

- Frontier C6+C18, pattern 3, full strengthened adjacency model: 184,607 variables / 2,417,012 clauses, timed out at 180.27s, 90,001 conflicts.
- Frontier C6+C18, pattern 3, retain four-strand tests with at most three B edges: 144,084 variables / 1,884,433 clauses, timed out at 120.13s, 63,019 conflicts.

- Frontier C12+C12, generic full model with at-least-two simultaneous core-to-core and root-endpoint no-removal: 178,803 variables / 2,103,043 clauses, timed out at 120.26s, 143,647 conflicts.

No case at total length 24 has yet been excluded. A timeout does not distinguish SAT/UNSAT.