# Exact local tree combination for the six-copy amalgam; removal of individual exponent restrictions

Dec 30 2026. Subsidiary odd-relator K only. Let p=31 or43, a=216/46655, U=[[1,0],[a,1]], J=[[0,-1],[1,0]]. Then A=U J U^-1, and
 U^-1 D_3 U = [[1/216,0],[1,216]].
Since v_p(a)=-1, E=<A,D_3> fixes vertex w=U v0 in the Bruhat–Tits tree, distance 2 from standard vertex v0. Its reduction at w, after conjugating by U, is generated projectively by J and a lower unipotent of nonzero parameter, hence is full PSL2(F_p). The adjacent vertex x+ on path w to v0 is Q v0 where Q=diag(1,a) (determinant not necessarily 1 but GL2 acts on tree). Indeed Q^-1 U=[[1,0],[1,a^-1]] gives lattice of index p whose residue line at x+ is span(1,1); x+ is adjacent to v0. In U coordinates the direction from w to x+ is span(e2), because U^-1 Q=[[1,0],[-a,a]] is projectively equivalent to [[a^-1,0],[-1,1]], with mod p image span(e2).

The three distinct vertices w_i^+=D_i w (i=0,1,2) are adjacent to common x+ and have distinct directions span(1,36^i) there. For w_i^-=D_i B w, they are adjacent to x−=B x+ opposite x+ at v0 and are also distinct by the same order-three residue calculation. Thus all six leaf vertices form a finite star-with-two-branches subtree. Its distances between distinct leaves are 2 for equal sign and 4 for opposite signs. The common t=D_3 fixes this entire finite tree.

## Exact good-factor criterion from leaf-edge action

For e in E, say e is p-good if it moves the direction at w toward x+. This is equivalent to the upper-right entry of U^-1 e U being nonzero mod p. For a conjugate copy use its own leaf and inward edge, equivalent to the same test pulled back to E. The criterion is unchanged by multiplying either side by powers of t (which preserve the inward edge direction).

Write a shortest nonedge syllable in E, stripping exterior powers of t, as A D_{3n1} A ... D_{3nk} A (k may be zero). Projectively mod p in U coordinates, A=J, and t maps to V(η)=[[1,0],[η,1]] where η=216 mod p=±1. Thus t^n maps to V(η n). By direct multiplication, the upper-right entry of J V(η n1) J ... V(η nk) J equals a nonzero sign times η^k K(n1,...,nk), where K0=1,K1=n1,Kj=nj K_{j−1}−K_{j−2}. This follows either by multiplying J V(x)=[[-x,-1],[1,0]] or its companion determinant recurrence. Therefore the syllable is p-good EXACTLY when K is nonzero mod p. No assumption on individual n_j being prime to p is needed; even zero entries in the continuant sequence are permitted. Every single-A syllable is automatically p-good at both primes.

## Tree normal form for arbitrary number of good syllables

Let g=e_1...e_m be a cyclically reduced six-copy word, each e_j nonedge and in a copy distinct from the adjacent one, including cyclically, m≥2. Suppose every e_j is p-good at one common p. Then g is hyperbolic in this local tree, with translation length
   sum_{j=1}^m d(w_{type(j)},w_{type(j+1)}).
In particular g is nonidentity (and not a rational parabolic).

Proof: build a path by concatenating translates of the geodesic segments joining consecutive leaf vertices, starting at w_{type(1)}. The segment from w_1 to w_2 is translated by e_1, giving segment from w_1 to e_1 w_2, because e_1 fixes w_1. Next translate segment [w_2,w_3] by e_1 e_2, etc. Final endpoint is gw_1 (the cyclically final copy is followed by first). At each junction cancel the common prefix before comparing directions. The incoming segment ends along inward edge toward the star center; the outgoing is the image under the next factor of that same inward edge. Goodness gives distinct directions, so no backtracking. This also holds at junctions of all translates by g^k, including first/last, by cyclic reduction. The bi-infinite concatenation is therefore a geodesic invariant line translated by the length asserted. In the rational embedding a parabolic (trace ±2) acts elliptically on any finite-place tree: it is rationally conjugate to a unipotent, whose integer powers are bounded p-adically. Thus it cannot be this g.

## Scope and additional precision

A cyclically reduced extra relation must have some syllable with K divisible by31 and some (possibly different) syllable with K divisible by43. All such syllables have at least two A factors. This is an exact all-word criterion removing the unnecessary prior hypothesis that every bad exponent be individually nondivisible by p. The two-prime leading-continuant condition is intrinsic to the local tree, not just a formal valuation estimate. Combined with the disjoint real bands, every extra relation needs at least TWO single-A syllables and at least one high-complexity syllable non-good at each prime. The local compact groups themselves have full neighbor action, so no claim the inward-edge stabilizer is only <t>: nonedge bad continuants really occur, e.g. A D_{3p} A. The remaining problematic relations mix those leaf-midpoint stabilizers and short real syllables; no full K faithfulness or original Springer witness.
