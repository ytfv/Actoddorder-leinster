# Infinite mixed support and finite character pinning: a quaternion obstruction to a topology-only argument

This is NOT a Springer counterexample. It isolates why the precise split-rational/no-finite-quotient hypothesis must enter the no-finite-hitting-set branch.

Let D be the quaternion division algebra over Q ramified at exactly infinity and a finite prime r, O a maximal order, and J=SL_1(D)(Q). At every prime p≠r identify D_p with M_2(Q_p), O_p with M_2(Z_p) up to conjugation. The norm-one group at r is compact and the real norm-one group is compact SU(2). Then:

* There is no nonidentity unipotent: (x−1)^2=0 implies x=1 in a division algebra.
* J acts properly on the restricted product of the split local trees, because its intersection with the product of standard maximal compact subgroups is the finite group O^1 (a discrete subset of the compact real norm-one group). At r the norm-one group already lies in the maximal order. A finite subgroup in a Hausdorff group is discrete, and shrinking an open neighborhood of the identity establishes restricted-product discreteness.
* Every finite projection to split local factors is dense by strong approximation for the simply connected absolutely almost simple group SL_1(D), away from an additional split place outside the chosen set.
* For a finite S of split primes, Γ_S=O[1/S]^1 is an irreducible cocompact lattice in the product of SL_2(Q_p), p∈S. This is the anisotropic S-arithmetic lattice theorem, dropping the compact real factor. Strong approximation away from any p∈S shows density on every proper subproduct. Hence the minimal projection-discrete support of Γ_S has arbitrarily large cardinality as S grows. For a singleton S={p}, Γ_S is infinite and every infinite-order element has a nonintegral trace at p (otherwise its powers would be relatively compact there, contrary to discreteness). Such words yield arbitrary disjoint trace-denominator supports in J.

## Finite character pinning persists

For |S|≥2, Γ_S has finitely many semisimple degree-two determinant-one complex characters. Here are details using standard arithmetic theorems.

1. Γ_S is finitely generated (cocompact action on finite product of locally finite trees). Every finite-index subgroup has finite abelianization by the Margulis normal subgroup theorem (its derived subgroup is noncentral by Zariski density). Thus there are finitely many reducible semisimple degree-two characters.

2. An infinite irreducible non-Zariski-dense subgroup of SL_2(C) lies in the normalizer of a torus. Such a homomorphism restricts to an abelian-image map on a subgroup of index ≤2, impossible by the preceding FAb property. Finite-image irreducible representations also have finitely many characters: cyclic/dihedral/binary dihedral images have bounded order by FAb and the finitely many possible index≤2 subgroups, and the exceptional finite subgroups have bounded order by the finite-subgroup classification of SL_2(C). Finitely generated groups have finitely many maps into each fixed finite group and only finitely many two-dimensional characters of it.

3. Suppose there were infinitely many remaining characters. The affine SL_2 character variety, defined over Q and of finite type, would have a positive-dimensional irreducible component containing a nonempty Zariski open of Zariski-dense characters. Indeed reducibility is closed, the other exceptional characters above are finite, and the character of an irreducible representation determines its conjugacy class. Some trace function f for a fixed word is nonconstant on this component (traces distinguish semisimple characters). Work over Qbar and choose q outside S and outside the ramification set of D. The image of the indicated open under f is constructible and cofinite in the affine line. Pick rational t in that image with v_q(t)<0. There is therefore a representation over Qbar in the open with trace t. Embed its finite coefficient field into Qbar_q; the coefficients lie in a finite extension k/Q_q. Zariski density and v_q(t)<0 make this an unbounded Zariski-dense representation Γ_S→SL_2(k).

4. Margulis nonarchimedean superrigidity for S-arithmetic groups of total S-rank≥2 prohibits any such unbounded Zariski-dense representation into a local field of residue characteristic q not in S: the source factor required by the superrigidity conclusion does not exist. This gives the contradiction.

In particular, every fixed finite word set lies in a stage with a finite rank-two trace set, not merely a character variety locally rigid at the given representation. The standard rank-two complex character of J is the reduced trace (rational), obtained by splitting D over C. Its restriction to every such stage is an isolated character.

References: Margulis, *Discrete Subgroups of Semisimple Lie Groups* (Springer 1991), Chapter VII, Theorem 5.14 (superrigidity, general local field target), Chapter VIII, Theorem A (normal subgroup theorem), and the standard strong approximation and anisotropic lattice results for simply connected almost simple groups. A convenient statement of the needed outside-S compactness consequence for Q_q targets is Theorem 4.15(a) in Calderoni, [Rotation equivalence and cocycle superrigidity](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12684); the general version over finite extensions is used above.

## Consequence and precise limitations

Arbitrarily large mixed projection-discrete supports, every finite projection dense for the full group, proper infinite restricted product cubical action, absence of nonidentity unipotents and even finite rank-two character pinning on cofinal support stages do NOT alone imply finite-dimensional flexibility. The example is an algebraic quaternion arithmetic group, not the actual hypothetical H: D is nonsplit over Q, and J has nontrivial finite quotients from the compact norm-one group at r (strong approximation gives nontrivial residue reduction, which is cyclic of order r+1). Its compact real place is not SL_2(R). It does not satisfy full Springer uniqueness.

Thus a uniform bound on the size of a discrete local subproduct for finite-stage pinning, or a cohomological flexibility bound independent of support, cannot simply be imported from product-tree topology; such a bound must use the actual split arithmetic and full representation conditions. No NIU gap closed.
