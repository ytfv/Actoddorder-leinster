# Compact-real density beyond root towers

## 1. Relative commutator adjunction theorem

Let L be finitely generated and D a geometric irreducible component of Hom(L,SL₂(C)) on which SU(2)-valued representations are Zariski dense. Set
    P = <L,x,y | [x,y]=w>,    w∈L arbitrary.
Restrict D to the open locus tr(w)^2−4≠0, assumed nonempty. Then the inverse image of this open under restriction Hom(P,SL₂)→Hom(L,SL₂) is irreducible, and its SU(2)-valued representations are Zariski dense.

In particular arbitrary finite sequences of mixed root adjunctions, free-generator steps, and relative commutator adjunctions transfer compact density through every component containing a natural representation for which the targets have distinct eigenvalues. The root-target hypotheses from the previous note are unchanged; no rational homology condition is needed.

### A. Geometry of the commutator fiber

Fix C∈SL₂(C) with tr(C)^2≠4. Let F_C={(A,B): ABA⁻¹B⁻¹=C}. Conjugate C to diag(λ,λ⁻¹), λ≠±1. The equation is equivalent to A B A⁻¹=CB.

Writing B=[[b,c],[d,e]], equality of traces gives e=λ b, and determinant gives λ b²−cd=1. This defines a smooth irreducible affine surface Q: smooth because the three partial derivatives cannot all vanish on it, irreducible because cd=λb²−1 defines a primitive irreducible polynomial linear in d over C[b,c]. Neither B nor CB can be central: otherwise equality of their traces would imply tr(C)=±2. Matrices B and CB with their same trace and neither central are conjugate in SL₂(C), including when their eigenvalues repeat.

Over the open Q° where tr(B)^2≠4, the choices of A form a torsor for the centralizer torus of B. This is a smooth family with irreducible one-dimensional fibers (after the étale eigenvalue cover, the eigenspaces can be framed locally and the centralizer is G_m). Its base is irreducible; a smooth open morphism with irreducible fibers over such a base has irreducible total space. To justify: any irreducible component must dominate the base since a nonempty open part maps to nonempty open; distinct components dominating the base would give distinct generic-fiber components. Thus the part of F_C over Q° is irreducible of dimension three.

The complementary subvariety where tr(B)=±2 has dimension at most two, since each such level in Q has dimension one (trace=(1+λ)b, λ≠−1) and centralizers of noncentral SL₂ matrices have dimension one. Every component of F_C has dimension at least three by the fiber dimension bound for a morphism SL₂²→SL₂ of dimensions 6→3, or the local three equations of a point in the smooth target. Hence no additional component is contained in the complement. The whole F_C is irreducible of dimension three.

### B. Smoothness

The differential of the commutator map f(A,B)=ABA⁻¹B⁻¹, in right-translated Lie-algebra coordinates, sends X,Y∈sl₂ to
    (1−Ad_{ABA⁻¹})X + (Ad_A−Ad_f)Y.
If Z∈sl₂ is trace-orthogonal to its image, then Z commutes with ABA⁻¹ and with f A⁻¹. Since f A⁻¹=(ABA⁻¹)(AB)⁻¹, Z commutes with AB, and then with A and B. If f≠I, the matrices A and B do not commute. The centralizer algebra of a nonzero traceless 2×2 matrix is commutative, so the only such Z is zero. The trace pairing on sl₂ in characteristic zero is nondegenerate; the differential is surjective. Thus the commutator morphism is smooth over the distinct-eigenvalue target locus (indeed over all C≠I).

### C. Compact points in every regular semisimple fiber

For C∈SU(2) with distinct eigenvalues, conjugate by a unitary determinant-one matrix to diag(λ,λ⁻¹). Take
    A=[[0,1],[-1,0]],    B=diag(t,t⁻¹),   t⁻²=λ, |t|=1.
Then [A,B]=C and A,B∈SU(2). At every such compact solution the real differential of the restricted commutator SU(2)²→SU(2) is surjective: its complexification is the surjective complex differential in B. The compact level set thus has a real-analytic manifold of real dimension three near that solution, and its tangent complexifies to the complex tangent of the smooth complex fiber. This is a maximally totally real submanifold of a complex dimension-three manifold; its complexification/holomorphic uniqueness principle implies it is Zariski dense in the irreducible complex fiber. More explicitly, local real analytic coordinates extend to local holomorphic coordinates by the nonsingular complex implicit function theorem, so a regular function vanishing on the compact neighborhood vanishes on a complex neighborhood and then on the full irreducible fiber.

### D. Pullback to the preceding component

The relative scheme over the open of D is the pullback of the smooth commutator morphism by evaluation of w. Therefore its projection is smooth, surjective, and has geometrically irreducible fibers F_C, hence its total space is irreducible by the same smooth-open argument. Given any nonempty open of that total space, its image is nonempty open of D. Choose a compact base point in the image by density. The nonempty open in the corresponding fiber meets its compact points by C. This proves the claimed density in the relative scheme. In a sequence from a free group the open stage schemes are smooth, so different components are disjoint and no component ambiguity occurs on the target opens. Taking closures gives density on the full components through the natural regular-target point. ∎

## 2. Consequences for non-power graph-of-groups embeddings

The above operation, together with the arbitrary mixed root-adjunction theorem, covers finite trees of free groups in which, after choosing a root vertex and free bases at child vertices, each edge basis element maps into the child as one of:
- a power of one free basis member;
- a commutator of two free basis members;
- a product of powers and/or commutators using disjoint basis members, with at least one final root or commutator block.

Require distinct edge basis elements to use disjoint blocks of the child's free basis; the parent images may be arbitrary words, including previous root and commutator generators. For a product block equation, add all but one of the constituent generators first as free, and solve the remaining root/commutator equation with modified target in the preceding group. Any unused free basis members are introduced freely. Each nontrivial final block of a faithful free child vertex NIU image has infinite order and hence distinct eigenvalues. This gives finite towers of the allowed operations even for nonabelian edges and for edge embeddings not given by powers.

A related broad class is attaching a compact orientable surface of genus ≥1 with boundary curves glued to arbitrary elements of the previous group (allow independent stable letters for additional boundary identifications). The surface relation is a product of handle commutators equal to a product of conjugated boundary targets. Adjoin all boundary-conjugation letters and all handle pairs but one freely, then solve the last commutator equation. Nonorientable surface attachments with a square block similarly use the root construction. Genus-zero attachments without handle or square blocks are not covered.

The pinning contradiction from the previous compact root-tower note applies unchanged: choose h∈H with |tr(h)|>2 and a finite pinning core K₀, then any compatible finite truncation P→K≥K₀ with regular-target root/commutator structure supplies a compact representation evaluating to a K representation, contradicting the pinned hyperbolic trace. Thus cofinal such non-power truncations are excluded.

## 3. Trace-equivalent conjugacy adjunctions

A further operation that preserves compact density under a checkable hypothesis is adjoining a conjugator
    P=<L,t | t u t⁻¹=v>.
Suppose tr(u)=tr(v) identically on the chosen preceding component D, and both matrices have distinct eigenvalues on a nonempty open. Over this open every pair is conjugate and choices of t are a torsor under the torus centralizer of u. The projection is smooth with irreducible fibers. For compact base representations, u and v have the same unitary eigenvalues and are conjugate by an SU(2) matrix. The compact solutions for t form a circle coset Zariski dense in the complex torus coset. The same fiberwise argument proves dense compact points on the extended component. This covers HNN relations identifying trace-equivalent words, not just conjugate words.

There is a nonabelian version: if two embedded edge representations are absolutely irreducible on an open and their characters agree identically on D for every edge word, the choices of t are a torsor for {±I}, finite étale. At a compact base point every determinant-one conjugator is unitary: t* t commutes with the irreducible unitary source image, so equals a positive scalar matrix by Schur, and determinant one makes that scalar 1. Thus compact density transfers on every branch. The identity of traces on D is essential; generally an HNN edge equation restricts the base to a proper compatibility subvariety, on which compact points of D need not remain dense.

## 4. Why Borel dominance alone does not suffice

For a general relative word relation W(x₁,...,x_k)=w, it is enough that the word morphism on the appropriate target open be smooth with geometrically irreducible fibers and that for every compact target in that open the compact fiber have a smooth compact point. Then the proof in §1 applies verbatim. Finite étale maps with all roots over compact points compact also suffice (the root theorem). But a general word map's complex dominance alone proves none of the required compact-fiber condition.

Concrete abstract countermodel: the almost-law results of Elkasapy–Thom (see [Klyachko–Thom, arXiv:1509.01376, introduction](https://arxiv.org/pdf/1509.01376)) give a nontrivial two-variable word W whose image on SU(2) lies as close to I as desired, in particular avoids trace 0. Consider P=<x,y,t | W(x,y)=t, t⁴=1>. By Borel dominance the complex trace map tr(W):SL₂(C)²→C is nonconstant, and it attains trace 0. Indeed compose with the standard dominant rational matrix charts, giving a nonconstant regular function on SL₂²; to see it attains 0 specifically, one may use the standard Fricke trace polynomial in three freely achievable traces tr x,tr y,tr xy: the polynomial is nonconstant, therefore surjective over C. Consequently a complex representation exists with tr(t)=0, and then t²=−I,t⁴=I. On every irreducible component through such a representation, tr(t) is constantly 0 because t⁴=I allows only the finitely many traces −2,0,2. But no SU(2) representation on that component can exist, since W is an almost law avoiding trace 0.

This is an abstract characteristic-zero relative word countermodel, not a faithful rational NIU subgroup example. In particular it does not settle whether the natural components of *all faithful rational NIU* groups meet the compact locus. It shows precisely why extending the theorem to arbitrary words by Borel dominance alone would be invalid.

## Status

These are new broad construction exclusions, not a full proof of Springer 19.79. Arbitrary nonabelian edge compatibility and the existence of a faithful rational NIU subgroup with a noncompact natural component remain unresolved.

## 5. Larger generic class: word maps with a smooth section

Let W∈F_r have exponent sum +1 or −1 in some generator (the generator need not occur just once; its positive and negative occurrences may be interleaved with arbitrary other variables). Denote its word map by f:SL₂(C)^r→SL₂(C).

**Proposition.** There is a nonempty conjugation-invariant Zariski open Ω⊆SL₂(C) such that f is smooth over Ω, all its fibers there are geometrically irreducible, and every fiber over C∈Ω∩SU(2) has Zariski-dense compact points. Among regular semisimple matrices, the complement of Ω consists of at most finitely many trace values.

**Proof.** Setting all other variables to I and the distinguished variable to C or C⁻¹ according to the exponent sign gives an algebraic section s of f; it takes SU(2) into SU(2). The differential of f is surjective along the section because f∘s=identity.

The generic fiber over K=C(SL₂) is integral (the total variety is integral and f dominant). It has a K-rational smooth point from s. Over an algebraic closure of K its irreducible components are permuted transitively by the Galois group, since the original fiber is integral. The smooth rational point lies on just one geometric component, which must be Galois-stable. Transitivity therefore gives only one component. In characteristic zero the generic fiber is also geometrically reduced. Thus it is geometrically integral. Standard constructibility of geometric fiber irreducibility allows shrinking the target to an open over which all fibers are geometrically irreducible. Generic smoothness allows also requiring smoothness over this open. For clarity, no irreducible component of the critical locus can dominate the target: the restriction of a dominant morphism to the smooth locus of that component would have a generically surjective differential in characteristic zero, contradictory to criticality in the ambient. Removing the closures of the finitely many critical images suffices for smoothness everywhere over the chosen open.

The word map is equivariant for simultaneous conjugation, so take the union of all conjugates of this open, which still has both good-fiber properties. On regular semisimple matrices, conjugacy classes are the fibers of trace; a proper invariant closed subset of the regular semisimple locus therefore includes only finitely many traces (the image in the affine trace line is constructible, and infinitely many would force a dense union of entire conjugacy classes). Finally every compact C in the open has the compact section point s(C), a smooth real fiber point because its real differential complexifies to the complex one. The maximally totally real argument of §1C implies compact points are dense in its irreducible fiber. ∎

This proves compact-density transfer for relative arbitrary word adjunctions W(new generators)=w(previous group) of this type when the natural target lies in Ω. The same holds if the target trace varies on the previous natural component and the natural word-map point is a submersion, even if its actual value lies outside Ω: smoothness at the natural point and the smooth preceding component force the natural branch to dominate the preceding component; it consequently meets the good open. Irreducible generic fibers imply there is a unique dominant component, on which the fiberwise compact-density argument applies. The condition on the natural point is needed to exclude vertical components over exceptional values.

This is substantially broader than isolated power or commutator blocks: the word may mix variables arbitrarily and have only net exponent ±1. No assertion is made that all regular semisimple values are in Ω or that a fixed rational target avoids the finite exceptional traces. More general words with smooth compact-compatible sections satisfy the same argument. Borel dominance alone, as §4 shows, does not supply such sections.

## 6. Extension to all words of nonzero rational abelianization

The preceding proposition has a further upgrade: geometric irreducibility of each generic fiber is not needed if every component contains a compact smooth point. Let W∈F_r have exponent-sum vector (e₁,...,e_r) not all zero, and d=gcd(e₁,...,e_r)>0. Choose integers k_i with Σ e_i k_i=d. Define s(A)=(A^{k₁},...,A^{k_r}). Then f(s(A))=A^d because these matrices commute. Thus s is a multisection from the power map q(A)=A^d, which is finite étale of degree d over the distinct-eigenvalue target open. All s(A) on this open are smooth word-fiber points because d(f∘s)=d q is surjective. Also if C is unitary and distinct-eigenvalue, every root A over C is unitary, so all the multisection points in the fiber are compact.

**Proposition.** There is a nonempty conjugation-invariant open Ω in the regular semisimple target locus such that f is smooth over Ω and **every irreducible component of every fiber over C∈Ω∩SU(2) has Zariski-dense compact points.** The complement among regular semisimple targets has at most finitely many trace values.

**Proof.** The generic fiber of f over K=C(SL₂) is integral because the source is integral and f dominant (also clear directly from the multisection and surjectivity of the power map on regular semisimple targets). Its geometric irreducible components are permuted transitively by Galois. Each geometric point of the power multisection lies on a unique component, since it is smooth. The subset of components hit by the multisection is a nonempty Galois-invariant subset, hence all components.

We detail why this generic statement spreads uniformly. First shrink the target to an open of regular semisimple values over which f is smooth by the critical-locus argument of §5. Choose a finite Galois extension of K over which the generic geometric components are defined and geometrically integral and all d points of the root cover are rational. Normalize the target in this extension; after shrinking, this is a finite étale cover Y'→Y of the target open. On pullback, the closures of the finitely many generic components are disjoint after further shrinking Y': their pairwise intersections have no generic fiber, so the closures of their images are proper closed subsets. There are no additional vertical irreducible components because the morphism is smooth and open. By constructibility of geometric integrality and the geometrically integral generic fibers of these closures, shrink once more to ensure each has geometrically integral fibers. The finite étale root cover splits over Y' into sections after this shrinking (its generic fiber splits, and the base Y' is normal). Each closure contains at least one multisection section, because its generic component is hit and the closure is closed. Remove the images of the discarded proper closed subsets of Y' from Y; these images are proper closed since the cover is finite, so the remaining open still nonempty. Thus at every remaining geometric target point, every fiber component is hit by a root multisection point. Finally enlarge the open by all its conjugates, preserving the properties by equivariance. Its regular semisimple complement has finitely many trace classes by the argument in §5.

For any compact target C in this open each irreducible fiber component now has a compact smooth multisection point. The real differential is surjective on the SU(2) tangent spaces, since its complexification is the surjective complex derivative. The maximally totally real argument of §1C proves density of compact points in each component. ∎

The same relative-adjunction consequences hold as before, even when generic fibers are disconnected: over the good open, after pullback to a smooth preceding component the map is smooth and open; each nonempty open of a component maps onto a nonempty open of the previous component, and fiberwise compact density in every component gives a compact point in the chosen open. Thus for any relative word W with nonzero rational abelianization and natural target in its good open, the compact-density induction works. It also works on any dominant component when the target trace varies and the natural word-map point is a submersion. This permits arbitrary repeated, interleaved variables and powers, not just root or commutator blocks. The exceptional trace values at which smoothness or multisection component coverage fails remain an essential unresolved issue for fixed targets.

## 7. Homologically trivial words with a dihedral monomial multisection

One can also cover some words in the commutator subgroup without isolated commutator blocks. Put D(a)=diag(a,a⁻¹) and J=[[0,1],[-1,0]], so J²=−I and JD(a)J⁻¹=D(a⁻¹). Suppose W∈F_r admits a substitution
    X_i=D(a)^{k_i}J^{ε_i},     k_i∈Z, ε_i∈{0,1},
whose value as an identity in the variable a is
    W(X₁,...,X_r)=σ D(a)^m,    σ∈{I,−I}, m≠0.
Then the generic-good-open compact-fiber proposition of §6 also holds for W, with the same relative-adjunction consequences.

**Proof.** On regular semisimple targets C, form the finite étale cover given by an ordered eigenvalue μ of C and a root a satisfying σ a^m=μ (where σ denotes the scalar sign). Choose g∈SL₂ carrying the ordered diagonal eigenbasis to that of C; the choices form a connected torus coset. The resulting tuple
    (g D(a)^{k_i} J^{ε_i} g⁻¹)_i
maps by W to C. The parametrizing space over the finite eigenvalue-root cover is a smooth torus torsor, so its composite map to the regular target is smooth. Since it factors through the word map, each of these tuple points is smooth in its word fiber. (The derivative of the composite is surjective.)

Over the generic field the image of this family is a Galois-invariant nonempty set of smooth points; therefore the set of geometric components it hits is invariant and nonempty. The components of the integral generic word fiber are Galois-transitive, as before, so every one is hit. For a given geometric eigenvalue-root sheet, the parameter torus coset is connected, and its image consists of smooth fiber points, so that image is contained in a single geometric component. To spread the coverage, take a finite Galois cover of a target open defining the geometric components and splitting all eigenvalue-root sheets, as in §6. After shrinking, the components are disjoint with geometrically integral fibers. On each sheet the ordered eigenvectors can be chosen rationally, hence give a section of the diagonalizer torus torsor after further shrinking (normalize the determinant by scaling one column). The corresponding word tuples extend as sections. Each generic component is hit by one of these sections, and hence continues to be hit over the good open. Since the whole torus coset is connected and all its images are smooth, the choice of its diagonalizer does not change the covered fiber component. Taking the invariant union of the good open gives the required conjugation-invariant good target locus.

Finally for C∈SU(2) with distinct eigenvalues, all the eigenvalue roots a have |a|=1; on each sheet one can choose g∈SU(2) diagonalizing C in the prescribed order. Then all matrices of the displayed tuple lie in SU(2). Every component on the good open therefore contains a compact smooth point and has dense compact points by the argument of §1C. ∎

This condition is explicit and checkable on free words. Modulo the finite central sign, the normalizer multiplication on a monomial translation and a parity is
    (u,e)(v,f)=(u+(-1)^e v,e+f mod 2).
For a word with zero ordinary exponent sums, any assignment of generator parities yields total parity zero. Its resulting translation exponent is a linear combination of the k_i (the corresponding sign-twisted exponent sums). If some parity assignment has a nonzero such coefficient, choose k_i making m nonzero. This covers many homologically trivial words, for instance [x,y] and arbitrarily iterated Engel commutators with x=J,y=D(a), which multiply the translation exponent by a nonzero factor. It does not cover every word: an element of the second derived subgroup has trivial image in the infinite dihedral quotient, and cannot give a nonzero translation exponent by this method. The condition is therefore a genuine but limited improvement on the nonzero-abelianization criterion.
