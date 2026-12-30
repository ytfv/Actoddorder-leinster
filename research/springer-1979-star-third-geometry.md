# STAR candidate geometry: exact finite certificate criterion and current tests

Status: smallest-support STAR candidate eliminated by explicit nontrivial unipotent. Third candidate remains unresolved. The tests below do not certify third NIU or Springer 19.79.

## 1. Smallest-support negative witness

The torsion-aware T5 folding backend is in springer-1979-star-torsion-folding.js. It certifies initial G0,G1 as C3*C3 with two vertices, one edge and cyclic vertex stabilizers of order three. For the direct mask3 mixed-corner group (T2b,T3b,T41 base), folding produces distinct projective involutions fixing the T5 base vertex:

X=[[11/12,5/4],[-53/36,-11/12]],
Y=[[-25674874541/12,111975641581/4],[-5886987325/36,25674874541/12]].

The global integral lattice basis P=[[3,0],[5,12]] satisfies the local constraints y congruent 3x mod4 at p2, x=3u,y congruent 2u mod3 at p3, and standard at p41,p5. Their integral conjugates are [[3,5],[-2,-3]] and [[44516944447,111975641581],[-17698120010,-44516944447]]. Product trace -45340216530, so this already disproves properness on all finite trees for that candidate. Exact original words (0=A,1=A^-1,2=B,3=B^-1,4=C,5=C^-1,6=D,7=D^-1) are 1753 and 5306246060353425342171753603524352421717537124, recovered by algebra agent.

The candidate is independently eliminated by the counterexample agent's stronger exact cusp: h=AD, g1=D A D^-1 A D^-1 A, g2=B A^-1 D^-1 A^-1 B^-1 A. X1=g1 h g1^-1 and Y1=g2 h g2^-1 share eigenline (236391:781) with eigenvalues -1/5,-5 respectively. Their commutator has determinant1, trace2, nonidentity. The independent exact script springer-1979-star-independent-witness.js verifies both statements.

The reusable springer-1979-star-modular-folding.js gives subgroup folding in PSL2(Z)=C2*C3, detects parabolic cycles of the partial T=S R action, and computes a global lattice basis by successive row-congruence kernels. The word-size cap is operational only. It tests the above two involutions as a parabolic-free dihedral subgroup; their product is hyperbolic. No generalized infinite-stabilizer fold termination was obtained.

## 2. Exact cube certificate (sufficient, not asserted necessary)

Suppose a group K acts on the product Y=T_{p1} x T_{p2} x T_{p3} by coordinatewise type-preserving automorphisms. Let Q be a cube (one edge in each factor) with eight corners v. Assign finitely generated subgroups A_v<=Stab_K(v), generating K collectively. For each adjacent corner pair v,w require the actual edge stabilizers inside the candidate groups to agree:
  A_v intersect Stab(w) = A_w intersect Stab(v).
Each is finite index in its corresponding A_v or A_w because the local tree has finite valence. This equality is computationally checkable by finite-direction Schreier generators and subgroup membership on an auxiliary tree where the A_v act discretely.

For any face F of Q define A_F as the subgroup of A_v fixing all face vertices, for a corner v in F. It is independent of the chosen corner: an element in A_v fixing the next corner lies in that corner's A group by the edge equality, so propagate across face edges. Equivalently A_F is the intersection of the A_v over its corners, and these subgroups are nested under faces.

Require also at each corner v that its A_v orbit of the three directions toward the opposite corner is the Cartesian product of its individual direction orbits. This is a finite calculation. It is a strong sufficient local fullness condition.

Construct X from K-indexed copies of Q, identifying two copies pointwise along a face F when their labels differ by A_F. This is a connected cube complex because the A_v generate K. It maps to Y by translating each copy via its label. The local link map at a vertex is injective: oriented edges in a coordinate have equal images exactly when their labels differ by the corresponding edge subgroup; the analogous face criterion follows from the face intersection formula. Links are also full in the ambient join of tree directions by the Cartesian-product orbit assumption. Consequently X is nonpositively curved and its map to Y is a local isometry. Unit cube sizes and finite links give completeness. The universal cover of X is CAT(0), and a local isometry into the CAT(0) target Y lifts to a global isometric convex embedding. Since the developing map factors through X, any deck transformation fixes its image pointwise, hence is trivial. Thus X itself embeds in Y, and the proposed corner groups are the **actual** K stabilizers of those corners.

If one such corner stabilizer acts discretely on an additional locally finite tree T_q, then its stabilizer of a T_q vertex is finite. Therefore K has a finite stabilizer at that vertex of Y x T_q; all other vertex stabilizers are commensurable with it (locally finite product), so K acts properly on Y x T_q. A rational unipotent is elliptic in every finite local tree, so this proves NIU. (It suffices to know discreteness of one corner group once the cube development has been certified; in practice all groups need membership backends for transfer computation.)

Algorithm: initialize opposite-corner groups G0,G1; for mixed corners generate direct face stabilizers transferred from both. For each oriented cube edge, enumerate the Schreier stabilizer of its selected local direction in A_v and transfer the generators to A_w, if not already members. Repeat to reciprocal saturation, then check link fullness. The procedure is not known to terminate. If an auxiliary-tree group ceases to act discretely, that disqualifies that auxiliary certificate, not necessarily NIU: one may require several auxiliary factors. If orbit tuple not full, a single-cube quotient is insufficient; other wall/complex constructions might be possible.

## 3. Third candidate exact finite compact sweep

Use the minimal-support rational matrices supplied by algebra:
A=[[1/2,-3/2],[1/2,1/2]],
B=[[-1109/2210,-11023/2210],[777/2210,3319/2210]],
C=[[-104116/135915,-647527/135915],[67123/135915,240031/135915]],
D=[[94/123,157/123],[-79/123,29/123]].
Support {2,3,5,13,17,41}. All have projective order three. See springer-1979-star-third-compact-sweep.js.

Enumerate all reduced words in the free product of the four C3 factors by forbidding consecutive letters from the same generator pair; dedup resulting projective matrices. At length<=8 (2,687,384 words), 2,880 distinct integral-trace matrices were found, all torsion traces 0 (776), +1 (1160), -1 (944). There were 1,828 inverse-class representatives. No noncentral trace +/-2. At length<=9 (16,124,312 words), 13,752 distinct integral-trace matrices and 7,612 inverse-class reps, no noncentral trace +/-2. Testing all pairs of distinct inverse-class integral-trace matrices at both bounds found ZERO products with integral trace. Since integral trace means elliptic at each finite tree, and two tree elliptics have intersecting fixed sets iff their product is elliptic, this excludes compatible fixed tuples for those distinct inverse-class elements in the finite list. It does not establish properness for all words. (Inverse choice irrelevant because tr(xy)+tr(xy^-1)=tr(x)tr(y).)

## 4. Third candidate initial cube folds and partial transfers

See springer-1979-star-third-cube.js. Partition G0=<A,B>,G1=<C,D>. Each fixes a tuple of adjacent vertices in T2,T3,T41:
P0_2=[[1,2],[1,0]], P0_3=I, P0_41=I;
P1_2=I, P1_3=[[2,3],[1,0]], P1_41=[[4,41],[1,0]].
All six direct mixed-corner stabilizer groups obtained by transferring from the initial opposite corners are nondiscrete in T5, but all certify discrete in BOTH T13 and T17, with exactly matching folded graphs:

- masks1,6: V4 E9, no vertex torsion;
- masks2,5: V6 E8, stabilizer orders 3,3,2,2;
- masks3,4: V8 E12, two stabilizers of order2.

The initial two endpoint groups are also discrete on T13. After generator extraction, counts for masks0..7 are [4,6,9,7,7,9,6,4]. Initial local links at endpoints have individual direction orbit sizes (3,4,3) and joint36; all six mixed corners have (3,4,42), joint504. All are full in the sense of Section 2 at this stage, but edge equality is not satisfied.

Missing oriented-edge transfer lists initially have lengths [484,408,426,36,40,420,424,484] (with repeats across lists allowed). Full-batch transfer is expensive. A partial algorithm adding only the smallest-height missing transfer per corner per round and refolding on T13 completed three rounds with every corner still discrete. Counts grew from [4,6,9,7,7,9,6,4] to [6,8,11,9,9,11,8,6] before the third update; missing transfer list lengths grew to [672,598,618,68,300,611,620,668]; endpoint0 p41 orbit enlarged from3 to42, endpoint7 remains3, all links remained full. No saturation certificate. Full transfer may produce unbounded vertex-group rank, or later stabilize; current calculations decide neither.

The candidate also has a split hyperbolic seed of length10, found by algebra agent; endpoint collisions and power-word searches are coordinated separately. The surviving gap is exact all-word NIU or an explicit unipotent, not another finite sweep.
