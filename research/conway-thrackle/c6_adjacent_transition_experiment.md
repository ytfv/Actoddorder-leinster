# Exact shared-order and crossing-face strengthening for C6 routes (30 Dec 2026)

## Sound constraints

`c6_adjacent_order_exact.js` augments previous route selectors and pair compatibility. For adjacent B edges with fixed routes, the previous compatibility relation checked whether *some* ordering of their crossings on every shared A segment permitted zero compulsory intersections. The new script enumerates the complete admissible mask set (at most six bits) and ties it to the actual order variables. A mask bit 0 means the first B edge's crossing precedes the second along the oriented A edge; face-boundary darts reverse this order on the other face. Each forbidden prefix subcube yields one clause conditional on the two selected routes. The recursive prefix cover is exhaustive: it branches on a remaining bit until the allowed set is empty (forbidden subcube) or fills all assignments on remaining bits (allowed subcube). All clauses are necessary for an actual thrackle.

For fixed C6 pattern 3, 9,924 adjacent ordered ordinary route pairs are compatible. They admit just 10,590 masks of 103,890 possible masks in these compatible pairs, and 21,486 individual pair/bit values are forced. Pattern 0: 6,306 compatible pairs, 6,972 masks of 69,036; 12,672 forced pair/bits.

`c6_transition_face_exact.js` additionally introduces a one-hot A-face variable for each B self-crossing. For an edge e, group all route transitions by preceding A label a (or -1 at initial gap), following A label b (or -1 at final gap), and face F. The group indicator is the exact OR of route selectors realizing it. If the group is active and a B self-crossing with f lies after the crossing with a and before the crossing with b, then that self-crossing must occur in F; omit the missing comparison at a terminal gap. Since both visits share the same one-hot face, they cannot lie in different A faces. This is necessary even without assuming the full four-strand constraints. The grouped formulation avoids duplicating a face constraint for every route selector.

## Model sizes and test
- 6+6 pattern 0, full exact-adjacent model: 8,683 vars / 169,393 clauses, including 51,634 new order clauses.
- 6+6 pattern 0, full transition-face model: 9,492 vars / 180,861 clauses, 710 transition groups with 2,130 crossing-face implications. Native Z3 reports UNSAT in 0.979s, 254 conflicts (known excluded case; no new result).
- 6+18 pattern 3, full adjacent-order model: 184,607 vars / 2,824,998 clauses, 407,986 new order clauses. Full transition-face model: 189,376 vars / 2,936,876 clauses. Two-B-only relaxation plus both strengthenings: 77,001 vars / 1,444,633 clauses.

## Root-preserving pattern reduction
The fixed cyclic root rotation is [A0,A5,B0,Blast]. Reflect the sphere and simultaneously reverse both cyclic lobe orientations about the root. Reflection reverses the cyclic root order, and label reversals swap both pairs, restoring the required rotation. On A edge labels i→5−i, reverse the full A crossing word and relabel each crossing; crossing sign bits transfer unchanged, because both oriented strands reverse, sorted labels reverse, and sphere orientation reverses (the last two sign flips cancel). The resulting involution on the existing 16 signed C6 patterns is (0 5)(1 4)(2 9)(3 8)(6 13)(7 12)(10 15)(11 14). Thus only representatives 0,1,2,3,6,7,10,11 need be examined for a complete C6-lobe exclusion; no claim of further symmetry reductions.

The stronger formula does not prove unrestricted Conway and takes no new frontier case as excluded unless actually solved.

## Actual bounded frontier outcomes
- 6+18 pattern 3, two-B-only four-strand relaxation plus exact adjacent masks and shared-face consistency: 77,001 vars / 1,444,633 clauses; native Z3 SAT in 11.245s, 4,695 conflicts. This is not a drawing.
- 6+18 pattern 3, full four-strand model plus both strengthenings: 189,376 vars / 2,936,876 clauses; native Z3 timed out in 120.71s, 48,423 conflicts. No verdict.

## Forced proper-chord refinement
`c6_forced_chord_exact.js` introduces exact route-group indicators for interior proper chords specified by ordered A-face boundary darts. For two independent B edges, consider an active proper chord on each in the same A face. If their four boundary darts are distinct and alternate on the face boundary, the actual proper chords must meet, by the Jordan curve theorem. The only permitted intersection of the two original B edges is their prescribed mutual crossing. Consequently that crossing must lie between the two endpoint A crossings on each of the two B edges; four conditional order clauses assert those comparisons. Distinct darts ensure alternation is independent of within-segment mixed order. No clause is generated when darts coincide or when they do not alternate. This is sound, incomplete proper-chord parity strengthening.

- 6+6 pattern 0 full model generated with forced chords: 10,262 vars / 203,411 clauses; 770 chord types, 15,984 forced-chord clauses (not solved).
- 6+18 pattern 3, two-B-only relaxation plus all three strengthenings: 79,991 vars / 1,791,561 clauses; native Z3 SAT in 8.015s, 5,177 conflicts. Thus even this significantly strengthened relaxation does not rule out the frontier.

No solver process remains running. 8+16 and 10+14 not tested in this run. For the next attempt, use exact proper-chord parity, including shared-dart order cases and nonalternation; alternatively generate clauses lazily from relaxed SAT models. Avoid simply rerunning the same full pattern3 formula.
