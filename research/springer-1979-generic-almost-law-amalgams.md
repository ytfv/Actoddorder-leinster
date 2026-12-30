# Generic almost-law amalgams over C: a counterexample to a weaker problem, not Springer

This note proves that avoiding unipotents and killing every finite-dimensional unitary representation are compatible for countable subgroups of SL₂(C), even with prescribed rational matrices in the initial subgroup. It does **not** produce a subgroup of SL₂(Q) or a group with a unique irreducible representation of each dimension. In the generic construction the transcendental traces give distinct Galois-conjugate two-dimensional irreducibles.

## 1. Three elementary facts

1. A torsion-free unipotent-free subgroup J of SL₂(C) has only semisimple nonidentity elements with distinct eigenvalues. Indeed a repeated eigenvalue is ±1; a noncentral repeated-eigenvalue matrix has a nonidentity unipotent square in the trace −2 case, while −I itself is torsion.
2. If g,h are noncommuting elements of such J, they cannot share a complex eigenline: simultaneous triangularization would make their commutator a nonidentity unipotent. Thus in an eigenbasis of a∈J\{1}, every element outside the centralizer C_J(a) has both offdiagonal entries nonzero.
3. If all nontrivial element centralizers in J are cyclic, each maximal cyclic C is malnormal. Indeed an element conjugating a nontrivial part of C into C must permute the two eigenlines. Preserving both centralizes C; swapping them gives an offdiagonal determinant-one matrix with square −I, impossible by torsion-freeness.

A finite-rank free group admits a generic representation into SL₂(C) with every nonidentity trace transcendental over Q. For example, choose independent transcendental entries a_j,b_j,c_j over Qbar and use the determinant-one matrices [[a_j,b_j],[c_j,(1+b_j c_j)/a_j]]. For each nontrivial word the trace is a nonconstant rational function of these variables: it takes value 2 at the trivial representation and a value different from 2 at any real Schottky representation (all nonidentity words hyperbolic). The determinant-one coordinate chart is dense, so the trace is nonconstant on the chart. Its generic evaluation is transcendental over Qbar. This also proves faithfulness and unipotent-freeness without relying on Borel dominance.

Any two transcendental complex numbers can be matched by an automorphism of C fixing Qbar. Extend each singleton to a transcendence basis over Qbar, biject the bases, and extend the resulting field isomorphism to algebraic closures. We use this automorphism on a NEW factor only, leaving every entry of the old factor unchanged.

## 2. Generic cyclic amalgam lemma

Let J₁,J₂ be torsion-free unipotent-free subgroups of SL₂(C), all nontrivial centralizers cyclic. Let c₁,c₂ be generators of maximal cyclic subgroups, with the same trace. After conjugation of the second factor identify c₁=c₂=a=diag(λ,λ⁻¹), where λ is not a root of unity. Suppose the matrix entries of both countable factors lie in a countable field L. Choose t∈C transcendental over L and conjugate J₂ by D(t)=diag(t,t⁻¹), leaving J₁ unchanged (or undo the initial simultaneous basis change afterward). Then the natural homomorphism

    J₁ *_{<a>} J₂ → < J₁, D(t) J₂ D(t)⁻¹ > ≤ SL₂(C)

is faithful and its image torsion-free and unipotent-free.

To prove this, a nontrivial element of the amalgam either is conjugate into one factor or has a cyclically reduced alternating representative

    A₁ D(t) B₁ D(t)⁻¹ ⋯ A_k D(t) B_k D(t)⁻¹,

with A_i,B_i outside <a>. Their offdiagonal entries are nonzero by Section 1. For each conjugated B_i, the leading term in t is t²(B_i)₁₂ E₁₂. Therefore the coefficient of t^{2k} in the trace of the alternating word is

    ∏_i (A_i)₂₁ (B_i)₁₂ ≠0,

using E₁₂ A E₁₂ = A₂₁ E₁₂ and tr(A E₁₂)=A₂₁. Its trace is a nonconstant Laurent polynomial over L, so is transcendental over L. It cannot equal ±2. Factor-conjugate words retain their original nonidentity traces. Thus no nontrivial element is killed or sent to a unipotent or torsion element.

The amalgam also has cyclic centralizers. In its Bass–Serre tree the stabilizers of two distinct adjacent edges intersect trivially, by malnormality in the relevant vertex group. Hence the pointwise stabilizer of a length-two path is trivial. A hyperbolic element's centralizer acts faithfully by translations of its axis, thus is cyclic. A nonidentity elliptic element fixes a vertex or a single edge (its fixed subtree has diameter at most one). Its centralizer preserves that fixed set, and the no-inversions action makes it a subgroup of a vertex or edge stabilizer, whose relevant centralizer is cyclic. This also proves that every nontrivial element of either original factor retains exactly its old centralizer: if its fixed set is one vertex this is clear, and if a single edge then its centralizer lies in the corresponding maximal cyclic of the factor. Therefore primitive roots of old elements are not enlarged. Section 1 gives malnormality for the next step.

## 3. Almost-laws and the ascending construction

We use the established almost-law theorem for compact matrix groups: for each n there is a nontrivial word v_n in finitely many variables whose values on U(n) satisfy ||v_n−I||≤ε_n, where ε_n→0 and the norm is the operator norm. See A. Elkasapy and A. Thom, *On the length of the shortest non-trivial element in the derived and the lower central series*, J. Group Theory (2015), Theorem 5.2 (https://doi.org/10.1515/jgth-2015-0007), and the almost-law discussion in Hui–Larsen–Shalev, *The Waring problem for Lie groups and Chevalley groups*, arXiv:1404.4786.

If needed replace v_n by w_n=[v_n,z] with a fresh variable z. This is nontrivial and not a proper power: in the free product of the old free group with <z> it has cyclically reduced syllable length four, and a proper power would have period two, forcing v_n=v_n⁻¹ and z=z⁻¹, impossible. Also ||w_n−I||≤2ε_n on U(n), using unitary invariance and the triangle inequality. Since U(d) embeds isometrically into U(n) for d≤n, the bound holds on U(d) as well.

Let X,Y be two independent variable sets. Define W_n=w_n(X)w_n(Y). This is a nontrivial word which is not a proper power: its cyclically reduced free-product syllable length is two, so no proper power can have that length except a power of a syllable-length-zero (elliptic) word, and W_n is hyperbolic for the free-product tree. Equivalently all its cyclically reduced powers have length 2|k|. Its values on U(d) have ||W_n−I||≤4ε_n for d≤n.

Begin with a generic free rank-two subgroup J₀ of SL₂(C) as in Section 1. At each finite stage J_n has cyclic centralizers, is torsion-free and unipotent-free, and all nontrivial traces are transcendental over Q. Choose a target nonidentity g among the elements already constructed, write g=a^k with a a generator of C_Jn(g), k≠0, and adjoin a generic free group on X,Y, identifying W_n with a. Indeed tr(a) and the generic tr(W_n) are transcendental, so apply a field automorphism to the new free factor only, then conjugate to match W_n to a. Both generate maximal cyclic subgroups, so Section 2 constructs the cyclic amalgam faithfully inside SL₂(C), using a fresh transcendental bending parameter. All nontrivial traces remain transcendental: old/factor-conjugate words had this property, mixed words are transcendental by the leading coefficient calculation. The cyclic centralizer and primitive root conditions needed for recursion are preserved by the lemma.

Use a dovetailed countable target enumeration: enumerate words on the finite generating list of each newly created stage, and run through the resulting finite initial lists repeatedly with increasing cutoffs. Every nonidentity element of the eventual union is then targeted at infinitely many unbounded stages. Each stage is finitely generated, all old matrices are retained, and the union J≤SL₂(C) is countable, torsion-free, unipotent-free, with nontrivial traces transcendental.

For any homomorphism ρ:J→U(d) and any g≠1, infinitely many stages target g, each time adjoining a relation a=W_n with a the same primitive root (up to inversion) of g, by centralizer preservation. For these stages n≥d, ||ρ(a)−I||≤4ε_n→0. Thus ρ(a)=I and ρ(g)=I. Every finite-dimensional unitary representation is trivial. A nontrivial finite quotient would give a nontrivial unitary permutation representation, so there are none. Also J is perfect: every nontrivial abelian group has a nontrivial homomorphism to the circle (a character of a nonzero cyclic subgroup extends since the circle is divisible).

This does not solve Springer 19.79. The natural two-dimensional representation of J is irreducible because it contains J₀, and field automorphisms can change any of its transcendental character values, producing inequivalent two-dimensional irreducible representations.

## 4. Refined prescribed-trace witness over C

The transcendental-target requirement can in fact be removed for the one-step free witness, provided rationality of the NEW matrices is not required.

Let a∈SL₂(C) be semisimple of infinite order, with eigenvalues λ,λ⁻¹ where λ is not a root of unity. Let L be a countable field containing its entries and these eigenvalues. Choose a basis so a is diagonal. Choose M∈SL₂(C) with generic entries and choose z transcendental over L(M). Put U=M diag(z,z⁻¹) M⁻¹. Every entry of M⁻¹a^jM is nonzero for j≠0: each relevant matrix-entry polynomial is nonconstant or a nonzero rational function of M since a^j is noncentral, and a generic M satisfies all of these countably many inequations.

The group <a,U> is free and unipotent-free. For a mixed cyclically reduced word a^{j₁}U^{m₁}⋯a^{j_k}U^{m_k} (all exponents nonzero), conjugate into the M-basis, where U is diagonal. The highest z exponent is ∑|m_i| and its coefficient is a product of appropriate entries of the matrices M⁻¹ a^{j_i} M (obtained by taking the positive-leading coordinate projector for each U^{m_i}); every factor is nonzero. Thus its trace is transcendental over L(M). The pure-power words are also nonidentity and non-unipotent. This proves the assertion, and in particular the traces of U and V=U⁻¹a are transcendental over Q. The pair U,V is a free basis by Nielsen transformation; each generates a maximal cyclic subgroup, and UV=a.

For a chosen nonproper-power word w in finitely many letters, take two generic free groups on variable sets X,Y. The words w(X),w(Y) generate their maximal cyclic centralizers and have transcendental traces. Match w(X) to U by a field automorphism and conjugacy, then amalgamate the first factor with <U,V> along this maximal cyclic, using Section 2. The centralizer of V stays its old cyclic subgroup. Match w(Y) to V and amalgamate again. The resulting abstract group is the free group on X∪Y: the presentation of <U,V> on its two free generators allows eliminating U=w(X), V=w(Y) in the two amalgam relations. It is faithfully represented without unipotents and

    w(X)w(Y)=UV=a

holds at the prescribed matrix. This construction works over C, with no rationality claim on the added entries.

Now for any existing countable, torsion-free unipotent-free linear subgroup K with cyclic centralizers, and a primitive-root element a∈K, use this construction followed by the cyclic amalgam lemma to adjoin an explicit W=w(X)w(Y) witness preserving every matrix of K. Consequently the ascending almost-law construction can begin with a rational Schottky subgroup and preserve those initial rational matrices. The new generic mixed words still give transcendental traces and defeat Springer uniqueness.

## 5. Rationality is the missing step

The generic proof uses transcendent parameters twice: to match word values and to ensure every nonconstant Laurent trace stays different from ±2. For any fixed finite list of reduced words in the cyclic amalgam, one can avoid the finitely many exceptional parameter values for that list, and if the factor matrices and eigenbasis are rational one can choose a rational parameter avoiding that list. But there are countably many reduced words; rational points are themselves countable and the argument does not exclude their all lying in the exceptional union.

Moreover, HLS word-width four over Q supplies rational solutions of an almost-law equation only in the ambient group; it does not guarantee compatible rational witnesses forming a unipotent-free group. Ordinary p-adic Schottky combination cannot fill this gap by changing primes: any fixed initial infinite finitely generated subgroup is compact at all primes outside its finite denominator support, hence cannot be discrete there; and once the union is dense at the finitely many remaining primes, a finite stage contains nontrivial elements in torsion-free compact principal congruence subgroups and is nondiscrete at every finite place. The analogous real obstruction follows from uniform identity exclusion for discrete groups containing a fixed non-elementary pair (Jørgensen inequality). Thus a successful rational construction would require genuinely nondiscrete unipotent-free extensions, not simply changing the place used for discrete combination.

No claim of rational specialization preserving the full infinite collection of word inequalities is made here. Nor does compact-representation killing alone supply the uniqueness of all noncompact irreducible representations.
