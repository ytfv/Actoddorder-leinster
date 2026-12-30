# Compact kernels of residual coset completions are necessarily large

Standing assumptions are those of growth2's bounded-normal-generation theorem, commit ad74be697b12f17b146623609df5f0cd8ccf8861. In the minimal-support branch write A=H∩SL₂(Z[1/S]), complementary completion G_A=G/(compact action kernel) with G=∏'_{q∉S} SL₂(Q_q), K=∏ SL₂(Z_q), and A dense in K. H has no nontrivial finite quotients and, in the Springer setting, no nontrivial finite-dimensional unitary representations. A is Zariski dense and discrete in an inside-S tree, hence has a finite-index free subgroup by the previously proved virtually-free tree argument (take its normal core to make it normal, still free). Its rank is at least two since A is not virtually cyclic.

For any finite-index B≤A let G_B be the closure of H acting on H/B, let π:G_B→G_A be the compact-kernel quotient from growth2, and write N=ker π. Put d=[A:B], and use bars for closures in G_B. The base-block stabilizer is \bar A and the base-point stabilizer is \bar B.

## 1. A finitely generated profinite kernel would be finite central

N fixes every block of the partition H/B→H/A. Each block has d points, so its faithful permutation action embeds N as a closed subgroup of

    ∏_{H/A} Sym(d).

In particular N is a profinite group of exponent dividing d!. The subgroup C=N∩\bar B is open in N of index ≤d.

**Proposition.** If N is topologically finitely generated, then N is finite central in G_B.

Proof. A topologically finitely generated profinite group has only finitely many open subgroups of any bounded index: each index-n subgroup gives a continuous permutation homomorphism to Sym(n), and there are only finitely many choices of images for a fixed finite topological generating tuple. The H-conjugacy orbit of C, consisting of open subgroups of its index, is therefore finite. H's action on this finite orbit must be trivial, by absence of finite quotients. Thus C is normalized by H, and since C is closed and H dense in G_B, it is normal in G_B. But C lies in the base-point stabilizer \bar B. Normality then makes C fix every point of H/B; faithfulness of the permutation action forces C=1. So |N|=[N:C]≤d. Conjugation by H on the finite group N gives a homomorphism to finite Aut(N), necessarily trivial, and density makes N central in G_B.

This does not claim that all compact normal subgroups of such a completion are topologically finitely generated. The next result shows the contrary.

## 2. Some finite-index residual subgroup forces an infinite, non-finitely generated kernel

**Theorem.** For some finite-index normal B⊲A, N is not topologically finitely generated, and has a finite quotient with a nonabelian alternating composition factor A₇. In particular N is infinite and nonabelian despite its bounded exponent.

Take a finite-index normal free subgroup A₀⊲A of rank≥2, and a surjection A₀→A₇ (A₇ is two-generated). Let B be the intersection of the A-conjugates of its kernel. The kernel is normal in A₀, so there are only finitely many distinct conjugates; B is normal finite index in A. A₀/B surjects onto A₇, so the finite group A/B has A₇ as a composition factor.

Continuous finite quotients of K have no A₇ composition factor. Indeed any such quotient kills an open neighborhood of the identity, hence factors through finitely many quotients of SL₂(Z_q/q^n). The kernel of reduction modulo q is a q-group, and the remaining finite SL₂(F_q) has only cyclic simple factors and (for q≥5) PSL₂(F_q). The exceptional q=2,3 groups are solvable. None of those simple groups is A₇: for odd q the order equation q(q²−1)/2=2520 has no integral q (the consecutive values at q=17 and q=18 straddle 2520), and q=2 is small.

As B⊲A, its closure \bar B is normal open in \bar A, and \bar A/\bar B≅A/B by the finite base-block action. The map π gives the exact sequence

    image(N → A/B) → A/B → π(\bar A)/π(\bar B) → 1,

with the first image equal to the kernel: if π(a)∈π(\bar B), then a differs from some b∈\bar B by an element of N. The last quotient is a continuous finite quotient of K, since π(\bar A) is the base compact stabilizer of G_A. It has no A₇ composition factor, so the finite image of N in A/B has an A₇ composition factor. If N were topologically finitely generated, §1 would make it finite central, whose image is abelian, impossible.

Thus the no-finite-quotient hypothesis forces these completions to have genuinely large profinite kernels. In particular any attempted uniform congruence-kernel finiteness, finite-rank profinite presentation, or topological finite generation of all such kernels would itself contradict the Springer candidate. This is a concrete new sufficient route to contradiction, but none of those finiteness statements follows simply from bounded normal width.

## 3. What stationary compact-kernel actions reveal, and why they do not automatically yield finite-dimensional reps

H acts on N by continuous automorphisms (conjugation), preserving its Haar probability. The Peter–Weyl decomposition of L²(N) is an orthogonal sum of the finite-dimensional matrix coefficient spaces of continuous irreducibles σ of N. H permutes these spaces.

If σ has finite H-orbit in the dual, their direct sum is a finite-dimensional unitary H-representation. Under full Springer uniqueness this representation is trivial: any nontrivial symmetric-power constituent is unbounded on the real-dense H. Thus H fixes every coefficient of σ pointwise (Haar full support and continuity upgrade almost-everywhere equality of continuous functions to equality everywhere). Density of H in G_B implies that all G_B conjugations fix these functions. In particular N's inner conjugations fix σ pointwise, so σ(N) commutes with itself and Schur's lemma makes σ one-dimensional. Conversely a one-dimensional character of N invariant under G_B conjugation gives a fixed coefficient.

Consequently the only finite-orbit irreducibles of N are G_B-invariant characters; equivalently they factor through the compact abelian quotient N/closure([G_B,N]), where [G_B,N] denotes the subgroup generated by all commutators. Any coefficient from an infinite dual orbit cannot contribute to an invariant vector, since the norms of its projected components would be constant across an infinite orthogonal orbit, contradicting square summability. Thus the invariant factor of the conjugation action is exactly the character space of that abelian quotient. In the important case N perfect, this compact probability action is ergodic with no nonconstant finite-dimensional unitary subrepresentations, not a source of an exotic finite-dimensional representation.

This identifies the challenge: large finite quotients of N can all move in infinite H-orbits. Bounded normal generation of H by residual finite-index subgroups gives no evident finiteness of these dual orbits or additional recurrence on the noncompact H/A completion.

## 4. Explicit abstract countermodel: full uniqueness, bounded normal generation, and an infinite compact kernel coexist

To demonstrate exactly why abstract representation rigidity and bounded normal generation alone cannot finish the argument, let L be a known Springer-type group, e.g. SL₂(Q) with its usual abstract finite-dimensional irreducibles. Let A₁=L∩SL₂(Z_p) in a fixed p-adic factor, I=L/A₁ (an infinite transitive set), F a nonabelian finite simple group, and

    W=(⊕_{i∈I} F_i) ⋊ L

with L permuting lamp factors. Write D=⊕ F_i for the restricted direct sum (finite support).

Every finite-dimensional complex representation of W kills D. Indeed if one F_i acts nontrivially then all do, by transitivity and conjugacy. Restrict to any m distinct factors F^m. Its representation is semisimple and each irreducible constituent is a tensor product of irreducibles of the factors. A constituent nontrivial on k factors has dimension at least 2^k≥k. Summing over constituents, the total number of factors acting nontrivially anywhere is bounded by the original vector-space dimension. Taking m larger than that dimension contradicts nontriviality on all factors. Thus finite-dimensional representations of W all factor through L, so W has exactly the same irreducible counts and no nontrivial finite quotients. It is also perfect since both D and L are perfect.

Set A'=D⋊A₁. Let i₀ be the base coset, and let B'=D_{i₀=1}⋊A₁ where D_{i₀=1} consists of lamps trivial at i₀. The latter is a normal subgroup of index |F| in A'. Both groups are commensurated by W. The action of W on W/A' is the ordinary action of L on I, so its completion is G_{A₁} (the projective local group). The coset action on W/B' identifies with I×F by mapping (d,h)B' to (h i₀,d_{h i₀}). Left multiplication becomes

    (e,g)·(i,f)=(g i, e_{g i} f).

Its closure is exactly the compact wreath extension

    F^I ⋊ G_{A₁}.

Indeed the finitely supported lamps are dense in F^I in the product topology, and L is dense in G_{A₁}; the described action is continuous and faithful. Conversely any pointwise permutation limit preserves the block relation, yields a block permutation in the closed G_{A₁} action, and determines multiplication by one element of F on each block, hence belongs to the indicated extension. Its compact kernel is the full product F^I, infinite, perfect, bounded exponent, and not topologically finitely generated.

The subgroup B' boundedly normally generates W: base elements (1,h) need at most five conjugates since A₁ boundedly normally generates L by elementary/root decomposition in the dense local group as in growth2; each D element is a product of at most two lamp elements in conjugates of B' (split off its i₀-coordinate, putting that one into a conjugate forbidden at a different coordinate). Hence width at most seven. The general finite-index normal-generation argument of growth2 also applies abstractly to any finite-index subgroup of A', since W has no finite quotients and its A'-completion has no continuous discrete quotient.

The conjugation action on the compact kernel F^I has Haar product probability. By the preceding representation argument, all nontrivial dual orbits are infinite and the probability action is ergodic with no nonconstant finite-dimensional invariant subspace. Thus it presents the exact obstruction to promoting finite-coordinate compact-kernel data into a new finite-dimensional representation.

This is **not a faithful rational image** or a counterexample to Springer's conclusion: its lamp group is a large normal kernel killed by every finite-dimensional representation, including the standard one, and W projects onto L. Rather it shows that the newly obtained compact-kernel and bounded-generation phenomena are consistent with all abstract finite-dimensional uniqueness properties. Any actual contradiction in the rational residual A must exploit arithmetic or the discrete inside-S action beyond these abstract properties.

## Status

New sufficient target: prove finite generation of the compact kernels of Schlichting completions of finite-index residual subgroups, or even of the single kernel constructed from an A₇ quotient of a finite-index free subgroup. This would contradict §2. No such theorem has been deduced; the compact-kernel action supplies only infinite dual orbits, and the wreath model demonstrates why this is not enough.


## 5. Every semigroup-generating coset random walk is transient, without symmetry or moments

The complementary H/B action cannot instead yield recurrence by selecting a special adapted probability law. This conclusion uses perfectness, not the bounded normal-generation width.

**Theorem.** Let B≤A be any subgroup (finite index is unnecessary), and let μ be any probability on the countable perfect H whose support semigroup-generates H. The Markov operator P on ℓ²(H/B) has exponentially decaying powers: ||P^n||≤C θ^n for some θ<1. In particular the left-product Markov chain on H/B visits each finite set only finitely often almost surely.

Choose a prime q outside S. By local density there are two q-adic Schottky generators a,b∈H, forming a free group of rank two all of whose nonidentity elements are hyperbolic on T_q (choose disjoint attracting/repelling ping-pong domains). The free subgroup acts freely on H/B: a nonidentity free word fixing some hB would belong to hBh⁻¹, conjugate into K_q, and would be elliptic, a contradiction.

Consequently its unitary permutation representation on ℓ²(H/B) is a direct sum of regular free-group representations, giving the following uniform gap for T=(π(a)+π(a⁻¹)+π(b)+π(b⁻¹))/4:

    ||T||≤sqrt(3)/2,
    ||f−π(a)f||²+||f−π(b)f||² ≥ 4(1−sqrt(3)/2)||f||².

For completeness the first bound is the elementary 4-regular tree adjacency estimate. Root each component, use 2|f(u)f(v)|≤3^(-1/2)|f(u)|²+3^(1/2)|f(v)|² for a parent u and child v, and sum over edges. Each nonroot has three children and one parent, giving coefficient 2sqrt(3), while the root has coefficient 4/sqrt(3)≤2sqrt(3). Dividing the adjacency bound by four gives the norm estimate; expansion gives the second bound.

Let Q=supp μ and let D_m be the subgroup generated by all u⁻¹v for u,v∈Q^m. These subgroups increase because prepending the same letter leaves a difference unchanged. Their union D is normal in H: conjugation by s⁻¹ for s∈Q appends s on both sides of each difference and takes it into D_(m+1); and conjugation by s also preserves D because s⁻¹ is a positive word in Q by the semigroup assumption. The quotient H/D is cyclic, since all letters in Q become equal by the length-one differences. Perfectness forces D=H. In particular a,b both lie in one D_m for a finite m.

Write each of a,b as a fixed finite product of differences u⁻¹v from Q^m (inverses are again such differences). All chosen u,v have positive μ^{*m}-weight. With P=Σ μ(h)π(h), the exact Hilbert-space variance identity is

    ||f||²−||P^m f||²
      = (1/2) Σ_{u,v} μ^{*m}(u) μ^{*m}(v) ||f−π(u⁻¹v)f||².

It follows by expansion of the squared norm of an average of equal-norm vectors; the double sum converges absolutely. Each difference term occurring in the fixed words for a,b has norm square bounded by a fixed multiple of the right-hand side, because its coefficient is positive. The triangle inequality for a product of unitary differences, followed by Cauchy–Schwarz for those finite words, gives

    ||f−π(a)f||²+||f−π(b)f||²
        ≤ C_μ (||f||²−||P^m f||²).

Combining the free-group spectral gap gives ||P^m||<1, hence ||P^n||≤Cθ^n by splitting n into blocks of m. For every x,y∈H/B, the n-step transition probability is a matrix entry of P^n (choose π(h)δ_x=δ_{hx}) and is at most its operator norm. The sum over n is finite, for each point and consequently each finite subset. Borel–Cantelli proves the stated transience. No symmetry, finite entropy, finite first moment, or recurrence assumption on residual A has been used.

Thus every adapted law on the complementary commensurated coset completion escapes finite sets. This does not imply the same for a walk by A on its inside-S discrete trees (the earlier recurrence obstruction handles that differently), nor does it yield a contradiction: the complementary action is necessarily nonamenable and random-walk escape is consistent with BNG. It eliminates attempts to choose a generating law with compact-return recurrence in this particular coset completion.


## 6. Exact compact kernel: full simple direct product over a complementary coset direction

In the minimal-support branch we can sharpen §2 from a finite quotient containing A₇ to an exact compact kernel that is a full infinite direct product of A₇. Work with projective images to avoid the scalar center; quotienting by the finite center does not change the relevant density or finite-quotient assumptions, or infinite generation.

### 6a. The residual A is infinitely generated and surjects onto A₇

Fix an inside-S prime p at which A acts discretely on T_p. The non-elementary minimal invariant subtree is determined by the limit set, hence unchanged under passage to finite-index subgroups. Commensuration by dense H makes this subtree H-invariant. Since it is a nonempty subtree and the vertex action is discrete, invariance extends to the p-adic closure; the full local projective group is transitive on each vertex type, so the subtree is all T_p. If A were finitely generated, it would act cocompactly on this minimal subtree: choose one vertex and the finite union of paths to its images under finitely many generators; its A-translates form a connected invariant subtree containing the minimal subtree. Its quotient would therefore be finite. The tree quotient would be recurrent, contradicting our previous residual-tree transience theorem (f2c2108). Thus A is infinitely generated.

The quotient graph of groups for the projective A-action has finite vertex groups cyclic of order 1,2,3. Indeed a finite subgroup of rational SL₂ embeds in real SL₂, hence is conjugate into the real compact rotation group and cyclic; rational traces allow orders 1,2,3,4,6, giving projective orders 1,2,3. The determinant-one action on the tree preserves vertex types and has no inversions. Every nontrivial edge group is therefore C₂ or C₃ and maps isomorphically into both adjacent vertex groups, which have the same order.

Remove all edges with trivial edge group. Each remaining connected component with nontrivial vertex groups has constant group C_n (n=2 or 3), all edge maps isomorphisms, and graph-of-groups fundamental group a semidirect extension C_n⋊F_r, where r is the free rank of the underlying component graph: choose a spanning tree, identify all vertex groups along it, and use the remaining stable letters to conjugate the single C_n by automorphisms. This subgroup embeds in A by the Bass–Serre normal form. Since it normalizes a nontrivial finite cyclic subgroup of PSL₂(R), it is abelian (the nontrivial elliptic subgroup fixes a unique point of H², whose stabilizer is a circle). In particular r≤1. Every nontrivial component is consequently either C₂, C₃, or an extension C_n⋊Z surjecting onto Z, and is generated by at most two elements. Isolated vertices with trivial group contribute nothing.

Reattaching the removed trivial edges gives A as a free product of these component groups and a free group (again choose a spanning tree in the contracted graph and apply the normal form). Since A is infinitely generated, either this free group has infinite rank, or infinitely many of the nontrivial component factors occur. In the latter case infinitely many factors of one of the types C₂, C₃, or Z-quotient occur. In all cases A surjects onto A₇: use enough free generators, Z-quotients, order-two factors (map to double transpositions), or order-three factors (map to 3-cycles). The double transpositions generate A₇ because they generate a nontrivial conjugation-invariant subgroup of the simple A₇; the same applies to 3-cycles. Set all unused factors to the identity. This also supplies an ordinary finite quotient A→A₇ before projectivizing, by composition.

### 6b. The associated compact kernel is a full product of copies of A₇

Let F=A₇, take the preceding surjection A→F, and B its kernel. Then π(\bar B)=π(\bar A)=K_A, because K_A/π(\bar B) is a quotient of the simple F and is a continuous finite quotient of K, which has no F composition factor by §2. Hence \bar A=N\bar B. On the base block A/B, N acts through the full regular group F (equivalently N→\bar A/\bar B≅F is surjective), and the same holds on each conjugate block. We obtain a faithful closed subdirect product embedding

    N ↪ F^{I},   I=H/A,

with each coordinate surjective.

Classify such a closed subdirect product by declaring i~j if its projection onto F_i×F_j is the graph of an isomorphism (and i~i). By Goursat's lemma for the nonabelian simple F, every 2-coordinate projection is either the whole product or such a graph. The graph relations are transitive by composition, so ~ is an equivalence relation. On any finite collection of distinct equivalence classes the projection is the full finite product. To prove this last assertion inductively, a subdirect product with full projection onto the first m−1 factors has kernel of that projection on the final factor either F (giving the full product) or trivial (giving the graph of a surjective homomorphism F^{m−1}→F). Any such homomorphism uses one factor only: the images of different factors are commuting normal subgroups of F, so exactly one is nontrivial. The graph would contradict the assumption of distinct classes. The finite-coordinate surjectivity and closedness in the compact product now give

    N ≅ F^{J},   J=I/~,

with the other coordinates tied to their class representative by fixed isomorphisms.

Conjugation by G_B permutes the coordinate quotients and preserves ~. N acts trivially on the block set, hence the transitive action on J descends to G_A. J must be infinite: otherwise N would be finite, H would centralize N by absence of finite quotients, and closure would make N central (hence abelian), impossible since its projection onto F is surjective.

### 6c. The class set is an exact local coset space

The stabilizer L' in G_A of the base class contains K_A and is open (and closed). The permutation completion G_A is the product of the projective local factors in the restricted-product sense, with base K_A the product of their projective integral compact opens (the original local scalar centers are its action kernel).

An open subgroup of this product containing K_A is exactly a product with some local compact-open factors enlarged to the whole local group. To see this, if g∈L' has nonintegral q-component, commute g with elements of K_q supported at q. One such commutator is nonintegral at q: otherwise g_q K_q g_q⁻¹⊂K_q; unimodular Haar volumes of the compact opens agree, so equality holds; the normalizer of K_q is itself because it is the full vertex stabilizer and has no other fixed vertex. Thus L' contains K_q and an element outside it supported at q. Cartan decomposition places a nontrivial diagonal scaling in the generated subgroup; its powers conjugating integral root groups generate both full additive root groups, hence the entire local factor at q. Doing this for every q at which L' has a nonintegral component, and using that each adelic element is nonintegral at only finitely many primes, proves the claim.

Consequently J identifies with G_A/L', the coset set for the product of the local directions *not* enlarged to full factors. At least one direction remains because J is infinite. This yields an exact compact simple direct-product kernel over an infinite complementary vertex-coset direction set, not merely non-finite generation or unbounded profinite rank.

The structure sharpens the new necessary condition but does not yet violate any arithmetic property established for H. It resembles the wreath countermodel of §4, and its simple factors necessarily move in infinite orbits, so it does not in itself produce another finite-dimensional irreducible. A genuine contradiction would require excluding this full-product compact kernel for the faithful rational, inside-p discrete residual group; that additional exclusion is not known.
