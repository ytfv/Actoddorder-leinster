# Order-four symmetric closure: a one-reserve boundary

This is an exact negative boundary, not a counterexample to Springer: the reserve prime is deliberately missing from local density and the group has finite quotients.

## Proposition

For any odd prime p≡3 mod 4 there is a rational NIU subgroup F≤SL₂(Q), containing J=[[0,-1],[1,0]], such that its image in PSL₂(Q) is C₂*F_∞, F is discrete in SL₂(Q_p), and F is jointly dense in SL₂(R) times the full restricted product over all finite places other than p. In particular every infinite-order element of F has nonintegral trace at p.

Proof. In the p-tree, J fixes the standard vertex o. Its action on the adjacent directions is without fixed points since X²+1 is irreducible over F_p. Hence there is a branch X from o whose translate JX is disjoint. Choose infinitely many pairwise disjoint proper cylinders D_i^+,D_i^- inside X (both boundary disks and corresponding half-trees). Enumerate a countable base of nonempty open sets in the real times complementary restricted product.

For the i-th open set, choose a rational g₀ approximating the indicated real and finitely many local targets and integral at all other q≠p. This approximation follows directly from the elementary generators E(x),F(x) of the product of the indicated local SL₂ groups and the density of Z[1/(p∏_{q∈S}q)] in R×∏_{q∈S}Q_q, where S contains all specified primes. For the scalar density statement, clear the fixed local denominators, impose a simultaneous CRT congruence on the numerator of M/p^n, and vary that numerator in its CRT progression to approximate the real target with mesh tending to zero.

Choose rational lines v,w such that g₀v∈D_i^+, w∈D_i^- and v≠w. Let N_v,N_w be rational rank-one nilpotent matrices with coincident kernel/image v,w respectively; multiplying by integers makes them integral. Choose a fixed positive integer M divisible by sufficiently large powers of the finitely many specified primes other than p, and t=M/p^n. Then
g_i=g₀(I+tN_v)(I+tN_w)
has determinant 1 and, for all sufficiently large n, belongs to the prescribed open set: t→0 at R; at each specified finite prime q≠p its valuation can be chosen arbitrarily large independently of n; at every other q≠p the added factors are integral.

At p, t⁻²g_i tends to g₀N_vN_w, nonzero rank one with image g₀v and kernel w. The normalized inverses tend correspondingly to adj(g₀N_vN_w), image w and kernel g₀v. Since image and kernel of the first limit lie in disjoint cylinders, for n sufficiently large g_i sends the complement of the repelling half-tree into the attracting half-tree, and g_i⁻¹ does the reverse. One may see the vertex assertion from the rank-one limit on boundary lines: every end outside the repelling disk goes into the attracting disk, so convex hulls of the ends of that complementary half-tree map into the attracting half-tree. In particular o and all the other domains obey these inclusions.

Let F=⟨J,g_1,g_2,…⟩. Projectively J has order two. Reduced free-product words containing a generator g_i^{±1} move o into one of the disks' half-trees or its J-translate: read the word from right to left, applying the disjoint-domain inclusions and JX∩X=∅. Consequently the only projective elements fixing o are 1,J; this proves the projective free-product assertion and discreteness (the pointwise stabilizer of o and an adjacent vertex excludes J). The group F itself is discrete because the kernel of SL₂→PSL₂ is finite. It is NIU, since a nontrivial unipotent generates an infinite group of bounded p-adic powers and compact groups have finite intersection with a discrete subgroup. More generally any matrix of determinant 1 and integral p-adic trace has bounded powers (eigenvalues have valuation zero; even in a nonsemisimple case the integer coefficients in the Jordan powers are bounded). Thus every infinite-order element has v_p(tr)<0. Density away from p holds by construction.

## Consequence for *actual* symmetric commutators within the model

Every a=[J,g] is symmetric positive definite and inverted by J; the class is inverse-closed and sandwich-closed. For a=uI+A, b=vI+B write the tracefree symmetric matrices as vectors (d,w),(e,z). Put r=dz−we. Then tr[a,b]=2−4r².

If r≠0, [a,b] has infinite order in F. Indeed the only possible nontrivial projective torsion is conjugate to J so its lift has trace zero; this would require r²=1/2, impossible rationally. The lift -I is impossible because [a,b]=-I implies ab=-ba, while conjugation preserves the positive trace of a. The lift I would give r=0. It follows that v_p(2−4r²)<0, equivalently v_p(r)<0. In particular **the actual symmetric vectors' nonzero pair determinants all have a denominator at p**, regardless of how many palindrome operations are used. No nonzero half-integer determinant occurs. This model has the order-four element, exact trace and palindrome identities, joint density away from p, and no infinite-order globally integral trace; any argument relying only on those ingredients cannot prove the desired intermediate result.

The missing hypotheses are crucial. The model is discrete at the selected p and its projective free product has a quotient C₂, so it does not satisfy no-finite-quotients or full Springer uniqueness.

## No unrestricted root-closure deduction even in the full ambient group

The ambient SL₂(Q) satisfies full Springer uniqueness. Its symmetric commutator c=[J,E(1)] has trace 3. Any rational determinant-one square root x would satisfy tr(c)=tr(x)²−2, requiring tr(x)²=5. Thus c has no square root in SL₂(Q). In particular uniqueness cannot imply square-root closure of the symmetric commutator class, even where all other strong arithmetic conclusions hold. More generally the necessary trace equation for an m-th root is the Chebyshev equation P_m(tr x)=tr c; rational torus membership is a genuine constraint.

No argument here proves exclusion of order four under the full assumptions, or supplies an integral-trace element there. The single-reserve model identifies why palindrome/norm identities and complementary approximation alone do not do so.