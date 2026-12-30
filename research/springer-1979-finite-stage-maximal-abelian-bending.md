# Finite-stage maximal-abelian bending obstruction

30 December 2026. This strengthens the earlier global abelian-splitting exclusion to a relative obstruction for a fixed finitely generated core inside arbitrarily large finitely generated stages. It does not force such a splitting and therefore does not establish a nonidentity unipotent.

## Hypotheses and statement

Assume H <= SL2(Q) satisfies the Springer subgroup hypotheses and contains no nonidentity unipotents. For each finite subset S of H there is a finitely generated subgroup J containing S such that in every larger finitely generated stage Gamma between J and H, the group <S> fixes a vertex in every Bass–Serre tree from an amalgam or HNN splitting of Gamma over a noncentral abelian edge group maximal abelian in both incident vertex groups.

Here noncentral means the edge group contains a matrix other than ±I. Maximality is relative to each incident vertex group, not to Gamma. This is independent of finite generation of the vertex groups. The fixed vertex is unique if <S> is nonabelian, since edge stabilizers are abelian.

## Matrix preliminaries

Every noncentral matrix in the NIU group Gamma has distinct eigenvalues: trace 2 is forbidden and trace -2 squares to a nonidentity unipotent unless the matrix is -I. Two noncentral matrices sharing a complex eigenline commute, for their commutator is upper triangular of determinant one with diagonal entries 1, hence identity. Consequently if E is a noncentral maximal abelian subgroup of a vertex group A and a in A preserves either eigenline of E, then a lies in E. In the common eigenbasis every a in A outside E has both off-diagonal entries nonzero. The full diagonal centralizer of the chosen edge group in A is precisely E.

## Lemma 1: amalgam bending detects each hyperbolic element

Suppose Gamma = A *_E B, E as above. Diagonalize E over C and put D(z)=diag(z,z^-1), z in C*. Keep A as its original representation and conjugate B by D(z). They agree on E, hence define a representation rho_z of Gamma in SL2(C).

For a hyperbolic element h in the Bass–Serre tree, a cyclically reduced conjugate is a1 b1 ... am bm, m>=1, with ai in A\E, bi in B\E. Expanding the bent trace as a Laurent polynomial, its coefficient of z^(2m) is
  product_i (ai)21 (bi)12,
since the unique maximal exponent term in each D bi D^-1 is z² (bi)12 E12. All factors are nonzero by maximality and NIU. Thus tr rho_z(h) is nonconstant.

## Lemma 2: HNN bending detects each hyperbolic element

Write Gamma=<A,t | t B t^-1=C>, B,C noncentral maximal abelian in A and T the given matrix of t. Choose B diagonal, so T sends its unordered eigenpair to that of C. Keep A fixed and replace T by T D(z); this respects all HNN relations. For h hyperbolic choose cyclically reduced normal form t^(eps1) a1 ... t^(epsm) am with epsi=±1, m>=1. The trace under deformation has degree at most m in z, with coefficient of z^m obtained from the product of rank-one leading terms
  L+ = T E11 = (T e1)e1^*
  L- = E22 T^-1 = e2(e2^*T^-1).
Writing Lsigma=u_sigma phi_sigma, the leading coefficient is exactly
  product_i phi_(epsi) A_i u_(eps(i+1)),
with cyclic indices, A_i the given matrix of a_i.

If B and C are not conjugate in A then every factor is nonzero:
- (+,-): phi+ A_i u- = e1^* A_i e2. Vanishing means A_i preserves B's second eigenline; therefore a_i in B, prohibited by cyclic reduction t a_i t^-1.
- (-,+): e2^* T^-1 A_i T e1 vanishes only if A_i preserves C's first eigenline; then a_i in C, prohibited by cyclic reduction t^-1 a_i t.
- (+,+): e1^* A_i T e1 vanishing would send C's first eigenline into B's second. Shared eigenline forces conjugated C to commute with B, and maximality of both in A makes a_i C a_i^-1=B, contradiction.
- (-,-): e2^* T^-1 A_i e2 vanishing would send B's second line into C's first. Same argument yields a_i B a_i^-1=C, contradiction.

If C=a B a^-1 for some a in A, replace the stable letter by s=a^-1 t. This gives the identical Bass–Serre splitting with associated subgroups B,B; a reduced normal form in s may be chosen afresh for h. Its matrix S normalizes B's eigenpair. It cannot exchange the lines, since a determinant-one anti-diagonal matrix squares to -I; the HNN exponent map Gamma -> Z sends s to 1 and kills A, and every finite-order element goes to 0. Hence S is diagonal. Furthermore NO element of A exchanges B's eigenlines: such a matrix would conjugate S to S^-1, contradicting the exponent map. Combined with the shared-eigenline property, no element of A has a zero diagonal entry in this eigenbasis. Deform S to S D(z). For (++), (--) the corresponding leading coefficients are nonzero scalar multiples of diagonal entries of A_i. For mixed signs they are nonzero scalar multiples of off-diagonal entries, since cyclic reduction requires a_i outside B. Again the z^m coefficient is nonzero.

This completes the lemma. The proof only uses a faithful NIU inclusion and the indicated maximality. It does not require irreducibility of the deformed representations of Gamma, since trace pinning below applies to all degree-two homomorphisms.

## Relative consequence

The already-proved finite-stage trace pinning says: for any finite set R in H some finitely generated J contains R and forces tr rho(r) in {2,tr_H(r)} for every r in R and every rho:J->SL2(C). The same holds on each larger Gamma by restriction. In particular use R consisting of S together with all pairwise products s_i s_j for s_i,s_j in S. By Lemmas 1 and 2 no member of R can act hyperbolically in any Bass–Serre tree of the given splitting type; otherwise its Laurent trace polynomial is nonconstant, impossible for the two-element trace set. Thus all generators and their pairwise products act elliptically. By the elementary tree lemma, elliptic isometries with disjoint fixed subtrees have hyperbolic product; hence the finite family Fix(s_i) is pairwise intersecting. Convex subtrees have the Helly property, so the family has a common vertex (no inversions). Then <S> fixes that vertex. If <S> is nonabelian and fixes two distinct vertices, it fixes their intervening edge, impossible in an abelian edge stabilizer.

This excludes more than a global abelian splitting: every fixed nonabelian core eventually occupies a unique vertex in every maximal-abelian splitting of each later finite stage, even HNN splittings with zero exponent sum for all elements of the core. It does NOT prove that all of a finite stage fixes that vertex. Enlarging the pinned set at the next stage does not imply that the earlier stage's chosen splitting extends; the exact obstruction is the missing control of splittings across the exhaustion.

Natural p-adic Bruhat–Tits stabilizers of nondiscrete Zariski-dense Gamma are Zariski-dense, not abelian. Thus this partial result cannot be applied directly to the natural p-adic actions; a different relative splitting structure is required.
