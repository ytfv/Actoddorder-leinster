# Rational projective permutation rank and the Springer hypothesis

This is a direct conditional criterion in the actual hypothetical image H, not in an auxiliary finitely generated arithmetic stage.

The latest main Kourovka PDF, https://arxiv.org/pdf/1401.0300 (accessed after the December 2026 update; p. 155, PDF page index 154), still lists 19.79 without a solved marker. The literal question is whether the unique complex irreducible representation in every positive dimension implies a quotient isomorphic to SL2(Q).

## Infinite permutation rank under NIU

Let H <= SL2(Q) have dense image in SL2(Q_p) at every prime p, and assume H has no nonidentity unipotents. Let x in P^1(Q), O=H.x, and H_x be the line stabilizer. Claim: H_x has infinitely many orbits in O. Equivalently the action on O has infinite permutation rank.

Proof. The subgroup H_x is upper triangular in a rational basis. Commutators of upper triangular determinant-one matrices are unipotent, so H_x is abelian. If projectively trivial, the claim follows from O infinite (density at one p). Otherwise choose a noncentral h in H_x. It has two distinct eigenvalues: a repeated eigenvalue would be ±1, and h or -h would be nontrivially unipotent (if -h, square h to obtain a nonidentity unipotent). The second eigenline y is rational since the rational first eigenvalue and determinant determine the other, and y is fixed by H_x since H_x centralizes h. In rational projective coordinates with x=∞ and y=0, every h' in H_x acts by r -> a^2 r for some a in Q^× (possibly inverse, depending on conventions). Thus distinct squareclasses in O ∩ Q^× give distinct H_x-orbits.

Choose r_j in O ∩ Q^× recursively: pick a prime q_j not appearing in the numerator/denominator of any previous r_i. H dense at q_j implies O dense in P^1(Q_{q_j}) because SL2(Q_{q_j}) acts transitively. The open set of finite nonzero r with v_{q_j}(r)=1 therefore contains a rational r_j in O. For each i<j, v_{q_j}(r_i)=0. Hence r_i/r_j has odd valuation at q_j and is not a square in Q. This constructs infinitely many squareclasses. No joint local density is needed. QED.

Consequently, establishing finite permutation rank for even ONE H orbit in P^1(Q) from the full uniqueness hypothesis would produce a nonidentity unipotent, and then the separately established one-unipotent theorem would finish the image step.

## Why the ordinary tensor characters do not directly give a finite-rank theorem

Every H-orbit of an ordered pair of distinct rational lines is Zariski dense in (P^1_C)^2, and is dense in (P^1(Q_p))^2 for every p: the corresponding SL2 orbit of the pair of distinct lines is the open subset of distinct pairs, and the orbit map is continuous and algebraic. Over Q_p one can rescale representative vectors of any pair to have determinant 1, proving transitivity on distinct ordered pairs. Thus all the infinitely many distinct orbitals above have identical Zariski closures and identical single-place topological closures.

Finite-dimensional algebraic matrix-coefficient functions cannot separate these orbitals by an invariant taking distinct constant values on them. Indeed a rational function defined on a nonempty open subset of (P^1)^2 and constant on the intersection with one dense orbital is constant on its entire domain. Likewise polynomial identities already hold on a dense orbital iff they hold on the entire ambient algebraic space. Character ring calculations involving symmetric powers and their algebraic tensor products therefore do not alone establish the required finite number of orbitals. This is a limitation of that particular polynomial route, NOT a proof that full abstract representation uniqueness cannot imply finite permutation rank through some other construction.

No primary theorem asserting finite rank for the rational projective action of a countable group with these abstract representation hypotheses was located. The exact unipotent gap remains open; no proof of 19.79 claimed.
