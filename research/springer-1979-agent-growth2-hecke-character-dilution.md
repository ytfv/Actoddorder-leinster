# Hecke character dilution, finite residual rank obstruction, and exact rigidity reduction

2026-12-30. This note studies positive-definite normalized class functions (characters in the operator-algebraic sense), not the ordinary finite-dimensional complex characters in the statement of Springer. It proves an exact obstruction to Hecke-averaging normalized trace laws, a finite-rank/compact residual criterion for an H-character to be trivial, and a reduction of H-character rigidity to its residual restriction. No nontrivial finite-rank H-character is constructed.

Work in the finite-adelically-discrete branch with A=H_S minimal infinite support, complementary density H→G^S=∏'_{q∉S}SL₂(Q_q), A=H∩K^S. We use the exact Hecke coset identification, arbitrary finite-index B≤A normally generating H (ad74be6), and the actual full Springer assumptions that H is perfect and has no nontrivial finite-dimensional unitary reps, where stated. Write Z for H∩{±I}, which is contained in A. A is Zariski dense.

## 1. Normalized Hecke induction of trace laws dilutes to the regular character

Let χ be any normalized positive-definite central function on A (possibly infinite-dimensional). For a finite double coset D=AgA, left coset representatives h_i, N=|A\D|, use Schreier cocycle h_i a=r_i(a)h_(σ_a(i)) as in 9b82438. Define

(T_D χ)(a)=(1/N) Σ_{i:σ_a(i)=i} χ(r_i(a)).

This is a character: take any tracial realization of χ on a finite von Neumann algebra and the block permutation representation over its N×N matrix amplification, with normalized matrix trace; only fixed diagonal blocks contribute. Alternatively induce the relevant restriction, using the finite index. Different transversal choices give unitary equivalent block constructions. In particular T_D maps normalized characters to normalized characters, and

**|T_D χ(a)| ≤ Fix_D(a)/N.**

This bound is uniform over the entire convex space of characters, with no finite-rank assumption.

Fix a complementary prime q. The sphere double coset of denominator q^k has N=q^(2k−1)(q+1) left cosets and identifies with primitive projective residue classes P¹(Z/q^(2k)Z); one can use the cyclic-index q^(2k) row-lattice/kernel classification from 9aa4840. Right multiplication by a∈A gives the local projective permutation (possibly on the dual line coordinate; transpose/inverse has same discriminant and conclusion). For a noncentral rational a, the fixed fractions tend to zero as k→∞: under the uniform visual measure on P¹(Q_q), the fixed reductions form a decreasing sequence of clopen sets whose intersection is the at most two projective fixed lines of a, measure zero.

An explicit NIU-sensitive bound is available. Put Δ=tr(a)^2−4, nonzero for noncentral NIU a. On each of the two disjoint primitive affine charts (one arbitrary integral coordinate, the other coordinate divisible by q), a fixed line mod q^n solves a degree≤2 polynomial f(t)≡0 mod q^n with integral coefficients and discriminant Δ. For example for a=[[a,b],[c,d]], the chart [1:t] has f(t)=b t²+(a−d)t−c. The identity f'(t)^2=Δ+4b f(t) implies, if n>v_q(Δ), that any root mod q^n has v_q(f')=v_q(Δ)/2 (necessarily integer). Strong Hensel then lifts it to an actual root at distance ≤q^(-(n−v_q(Δ)/2)); each actual root contributes at most q^(v_q(Δ)/2) residue classes. There are at most two roots per chart (linear case included). Consequently for 2k>v_q(Δ),

**Fix_D(a)≤4 q^(v_q(Δ)/2),  |T_(q,k)χ(a)|≤4 q^(v_q(Δ)/2)/(q^(2k−1)(q+1)).**

If Δ is not a square in Q_q there are no fixed classes once n exceeds its valuation. This bound could be sharpened by separating charts, but suffices.

For z∈Z central every coset is fixed and r_i(z)=z, so T_Dχ(z)=χ(z). Thus for any normalized trace law χ,

**T_(q,k)χ → the function supported on Z with the same restriction to Z, pointwise and uniformly over χ off Z.**

The limit is a character (central extension of the character on Z by zero, i.e. mixture of central-character regular sectors). Any common fixed point for all these normalized induction operators is center-supported and infinite-rank since A/Z is infinite. This is a precise negative outcome of *fixed-degree normalized induction averaging*; it does not say virtual invariance of a representation would imply Hecke-fixedness. Even χ=1 is not fixed by this induction: it becomes the permutation normalized trace. For an actual H-character restricted to A, χ(r_i(a))=χ(a) whenever the coset is fixed, so

T_D(χ|_A)(a)=χ(a)·Fix_D(a)/N.

The dilution persists even for perfectly compatible global representations.

Independent complementary prime transfers compose (same triangular Schreier product as 9b82438), now with the additional fixed-coset requirement for both indices, so compositions are exactly the indistinguishable corresponding mixed double-coset trace law. No positive-definite finite-degree law avoids the fixed-point loss by multiplying independent prime transfers.

## 2. Quantitative rank growth under the normalized trace transfer

Choose a fixed rank-two free subgroup of A with generators x,y (available as A infinite virtually free/Zariski dense). For the word ball of radius L, of size M_L=2·3^L−1, its elements are distinct modulo Z. Any pair difference is a nonidentity word of length ≤2L and noncentral NIU; its discriminant Δ has v_q(Δ)≤C L+C' for some constants at the fixed complementary q. Indeed the rational matrix height of bounded-letter words is at most exponential in their word length by submultiplicativity of denominator times real operator norm; numerator of Δ=tr²−4 is bounded by a constant times squared matrix height, and its denominator is a q-unit. Thus a nonzero integral numerator's q-valuation is at most logarithm of that height bound.

Take L=floor(c k) with c>0 small enough depending only on x,y,q. For all pair differences the preceding fixed-point bound then gives

|T_(q,k)χ(a_i⁻¹ a_j)| < 1/(2M_L), i≠j,

uniform over χ. The Gram matrix of this transferred character on the chosen ball has unit diagonal and strict row diagonal dominance, so has full rank M_L. Thus the GNS cyclic dimension/rank of T_(q,k)χ is at least 2·3^floor(c k)−1 for every starting normalized character χ. If a normalized trace comes from a degree-d unitary representation, its Gram rank is ≤d² (realize vectors as matrices in the Hilbert–Schmidt space). Hence fixed-degree trace laws cannot survive arbitrarily large normalized induction spheres, even if the starting characters vary at each k.

This is a genuine rank lower bound rather than an inference from infinite-dimensional GNS about a finite-dimensional representation. It gives no such rank increase for virtual restrictions which do not perform normalized induction.

A naive attempt to repair the fixed-coset loss by taking roots of traces around cycles need not preserve positive definiteness. One explicit example: A=⟨a⟩≅Z in BS(1,2)=⟨a,t|t a t⁻¹=a²⟩; the two left cosets in A t⁻¹ A are represented by t⁻¹,t⁻¹a and right a swaps them with cycle product a. Start with the normalized SU₂ character χ(a^n)=cos(nπ/2). Consider the rule which at even powers uses normalized fixed-block traces cos(nπ/4), and at odd powers takes the nonnegative SU₂ trace square root of the normalized cycle-product trace, namely sqrt((1+cos(nπ/2))/2)=|cos(nπ/4)|. The resulting proposed function has f(4)=−1 but f(1)=f(5)>0. A normalized positive-definite function on Z with f(4)=−1 necessarily has f(n+4)=−f(n) (the cyclic GNS vector is an eigenvector of a⁴ of eigenvalue −1), contradiction. Thus even this simplest cycle-root repair of the trace dilution fails positivity. This example is only an elementary operator-algebraic obstruction, not a rational NIU model.

## 3. Finite residual trace rank, and compact almost-connected residual image, force triviality

Let χ be any character on the hypothetical full Springer H, with tracial GNS π and faithful normal trace on M=π(H)''. Suppose **the closure K_A of π(A) in unitary L²-topology of M is compact and has finitely many connected components**. This includes the special case M_A=π(A)'' finite-dimensional, or compact Lie closure, and is more general than a globally finite-rank character.

For any h∈H the finite-index overlap of A and hAh⁻¹ implies their compact closures have the same identity component (a finite-index closed subgroup contains the identity component). Hence π(h) normalizes K_A°.

Restrict the faithful tracial character τ(k) to the connected compact group K_A°. Its unitary character decomposition by Peter-Weyl is a countable sum of normalized irreducible compact characters with nonnegative weights totaling one (the tracial state is central; the group is metrizable here from the separable GNS). The supported representations separate points of K_A°: if every supported irrep sends k to identity, then τ(k)=1, hence k=I by faithful trace and ||k−1||₂²=2−2Re τ(k).

Conjugation by H preserves this character, hence permutes the supported irreducible classes preserving their weights (uniqueness of compact character expansion). Each orbit is finite since each weight is positive. No finite quotients of H makes that permutation action trivial. For a supported irreducible σ, conjugation equivalence σ(h k h⁻¹)∼σ(k) supplies unitary intertwiners unique up to scalar; their classes compose, giving a projective representation H→PU(dim σ). Composition with Ad is an ordinary finite-dimensional unitary representation of H. Full Springer uniqueness says it is trivial; thus the intertwiner is scalar for every h, and σ(h k h⁻¹)=σ(k). Since supported σ separate K_A°, H centralizes K_A°.

It follows that K_A° consists of central unitaries of M (π(H) generates M). Since K_A has finitely many components, B={a∈A:π(a)∈Z(M)} is finite-index in A. By ad74be6 it normally generates H. All conjugates of π(B) are central, so π(H) is abelian; since H is perfect, π is trivial, hence χ≡1.

In particular **any nontrivial H-character must have infinite-dimensional residual GNS algebra**, and cannot even have compact almost-connected residual closure. If the residual closure is compact but with infinitely many components the argument stops: it still centralizes K_A°, but the preimage of central unitaries need not have finite index. No assertion that every compact profinite closure is ruled out is made.

There is a useful quantitative weakening requiring no compactness. Write d=[A:B] for a finite-index subgroup, and m_B=inf_(b∈B) Re χ(b). Since the tracial L² norm is conjugation invariant and subadditive on products of unitaries, the previous width ≤9d−3 gives

**sup_(h∈H)||π(h)−1||₂ ≤ (9d−3) sqrt(2(1−m_B)).**

For congruence-open B use width ≤5 instead. Thus χ trivial if there exists a sequence of arbitrary finite-index B with d²(1−m_B)→0; for congruence-open B mere m_B→1 suffices. In particular a nontrivial H-character cannot be continuous at identity in the residual complementary congruence topology (even just continuity of its scalar values). Conversely any fixed h with χ(h)≠1 forces a positive drop c_h/d² somewhere in each finite-index B, and a uniform positive drop on every congruence-open B. This quantifies a trace-law concentration obstruction, without proving that arbitrary residual characters concentrate or that abstract finite-dimensional uniqueness supplies such concentration.

## 4. Exact reduction of character rigidity to residual virtual restrictions

Even without full Springer uniqueness, suppose χ is an H-character such that its restriction to A is supported on Z. Then χ itself is supported on Z.

For h∈H\Z put J=A∩hAh⁻¹, a finite-index Zariski-dense subgroup of A. Choose infinitely many j_i∈J such that the conjugates h_i=j_i h j_i⁻¹ are pairwise distinct modulo Z (the projective centralizer of nonscalar h is a proper algebraic subgroup; a finite-index subgroup of J cannot lie in it). Their differences h_i⁻¹h_j lie in A because h⁻¹ J h⊂A, and are outside Z for i≠j. Since χ vanishes there, the GNS unit vectors π(h_i)ξ are pairwise orthogonal, but each has the same inner product χ(h) with ξ by centrality. Bessel's inequality gives χ(h)=0. This is independent of finite-dimensional representation counts.

More generally suppose χ|A=λ·1+(1−λ)ψ_Z where ψ_Z is a normalized character supported on Z. For any finite-index J≤A the invariant-vector projection P_J lies in M_A, with trace λ: this is computed in the cyclic restriction GNS of χ|A (the trivial part gives λ and the central regular sector has no invariant vectors under infinite J); in the full H-GNS the trace is still ||P_J ξ||². P_A≤P_J and the faithful trace equality imply P_A=P_J. H commensuration therefore makes P_A central in M_H (its conjugate is the invariant projection of hAh⁻¹ and their common finite-index overlap yields equality). On this central summand A acts trivially, so H does too by width≤5. On the complementary summand the restriction is ψ_Z, so the preceding orthogonality argument makes its H-character supported on Z. Thus χ is precisely a mixture of trivial and central-regular characters.

In particular **to prove H character-rigid in the expected way, it would suffice to prove this trivial/regular mixture for its virtual-invariant A-character restrictions.** Ordinary char rigidity of the full projective rational special linear group is known: Peterson–Thom, *Character rigidity for special linear groups*, https://math.vanderbilt.edu/peters10/petersonthom2013.pdf, Theorems 2.4 and 3.5, show PSL₂ of an infinite field has only trivial and regular extremal characters. Their proof uses unipotent root families and their conjugations, not merely faithful rational inclusion. It cannot be applied directly to a NIU subgroup. Even if one constructs an exotic H-character, abstract finite-dimensional uniqueness need not classify its residual restriction.

A related faithful-group obstruction to central averaging is elementary: real-dense H has no conjugation-invariant mean on H\Z. Map a nonscalar g to [g−tr(g)I/2] in the compact projective space P(sl₂(R)), equivariantly for Ad. An invariant mean would push to an Ad(H)-invariant Borel probability by Riesz on continuous functions, hence Ad(SL₂(R))-invariant by density. For a real diagonal matrix with three distinct adjoint weights, Poincaré recurrence forces any invariant probability to be supported on its three eigenlines (every other projective orbit converges forward to one of those lines, and is not recurrent). A generic conjugation makes the two triples disjoint, contradiction. Thus no general invariant-mean average over conjugacy can manufacture a central character here. This does not by itself prove character rigidity: characters are functions, not probabilities on the conjugacy set.

## 5. Exact abstract countermodel: invariant fixed-degree laws without fixed compact characters

Return to the infinite-free Nielsen model of 53aaee2. F=F_∞ on generators x_i, E generated by right Nielsen transvections x_i→x_i x_j; P=F⋊E is countable perfect and has no nontrivial finite-dimensional complex representation. G_abs=SL₂(Q)×P has the full unique irreducible representation property and no finite quotients, but not faithful rational two-dimensional inclusion.

The product space Hom(F,SU₂)≅SU₂^N has product Haar probability. This is invariant under every Nielsen transvection: conditional on all other generator images, replacing the i-th coordinate by its right product with the fixed j-th preserves Haar. It therefore gives an E-invariant probability measure on normalized degree-two compact characters of F after passing to conjugacy classes. Inner F actions are trivial on the character space. Almost every tuple has dense image (two independent Haar rotations avoid proper closed subgroups almost surely: each angle avoids the finite polyhedral angle list and π, and axes distinct almost surely), so the measure is on strongly irreducible characters. Yet there is no invariant such **point**, by the projective extension obstruction or the finite Nielsen block calculation in 53aaee2.

Its barycenter

χ_F(a)=∫ (1/2)tr τ(a) dμ(τ)

is a normalized positive-definite central function, invariant under all P-conjugations of F. It is neither trivial nor regular: χ_F(x_i)=0 by Haar averaging the fundamental irrep, whereas χ_F(x_i²)=−1/2 (using tr u²=(tr u)²−2 and ∫(tr u)²=1 by character orthogonality). Because F is normal in P, extend by zero on P\F; this remains a normalized positive-definite central function (block Gram matrix on F-cosets and conjugation invariance). Pull it back along G_abs→P. This is a nontrivial character of a full abstract Springer group even though P admits no nontrivial finite-dimensional representation. Its residual restriction is literally a law of fixed-degree strongly irreducible compact traces.

For a variant with **every sampled representation finite image of one fixed size**, take a fixed nonabelian finite group J and nontrivial irreducible unitary σ of J, and product uniform probability on Hom(F,J)=J^N. The Nielsen product maps preserve this Haar law for the same reason. The averaged character χ'_F has χ'_F(x_i)=0 and χ'_F(x_i^m)=1 for m the exponent of J, so again nonregular and nontrivial; extend by zero as above. Each sampled rep has degree dim σ fixed and image inside one fixed finite group, but the barycenter need not have finite residual rank (independent generator evaluations already prevent L² precompactness of the residual image). Thus invariant trace **laws**, even fixed finite-image size, do not imply an invariant compact character point or a finite GNS representation.

These models lack faithful rational embedding and the actual complementary local index patterns (F is normal). They are exact negative examples for the proposed purely abstract invariant-measure mechanism, not Springer counterexamples.

## Status

- Normalized Hecke trace induction uniformly dilutes to the regular-center sectors, with an exponential Gram-rank lower bound on fixed free cores. It does not preserve fixed degree or a nontrivial virtual compact character.
- A nontrivial H-character must have infinite-dimensional residual algebra and cannot have compact almost-connected residual image. Quantitative trace concentration on finite-index B would force triviality by bounded normal width, but no such concentration follows from uniqueness.
- Character rigidity reduces exactly to classifying virtual-invariant residual restrictions as trivial/regular mixtures; this is not proved.
- The infinite-free Haar law model shows why amenable/compact averaging of fixed-degree normalized traces, even if a law can be found, is insufficient for a finite-dimensional contradiction.

No construction of a nontrivial H-character whose actual faithful-rational residual restriction has controlled finite rank, nor proof of character rigidity for that H, has been obtained.
