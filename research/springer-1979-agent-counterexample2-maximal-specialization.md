# A maximal NIU specialization obstruction (2026-12-30)

This note establishes an exact obstruction to a generic rational adjunction scheme. It does **not** construct a Springer counterexample.

## 1. Base group: a regular integral Neumann subgroup

Let N ≤ PSL₂(Z) be any subgroup acting regularly (sharply transitively) on P¹(Q). Such classical Neumann subgroups exist; an explicit dart/permutation construction is recorded in `springer-1979-projective-orbit-criterion.md` (commit 77cb80bfa38f332f4210fa4584f1ee4c2cee1b4f). In particular, every nonidentity n∈N has no rational fixed point. Hence N contains no projective unipotent (parabolic).

We recall why N is maximal among NIU subgroups of PSL₂(Q). Let K≥N be NIU. If x∈P¹(Q) has nontrivial K-stabilizer, that stabilizer is abelian: the stabilizer is contained in a rational Borel, whose commutators are projective unipotents. A nontrivial stabilizer element t is therefore split semisimple, with distinct rational fixed points x,y. Any element of K fixing either x or y commutes with t (its commutator with t is projective unipotent), so K_x=K_y. Since the stabilizer is nontrivial, its two common fixed points determine y uniquely. In particular the partner pairing τ:x↦y is a well-defined K-equivariant involution without fixed points on the K-orbit of x, which is all P¹(Q) because N is transitive.

For each rational line x choose a primitive integer vector v_x representing it. The positive integer m_x=|det(v_x,v_{τx})| is N-invariant: PSL₂(Z) preserves primitive integer representatives up to sign, determinant absolute values, and the pairing. Hence m_x=m is constant.

Take a determinant-one rational representative of t with eigenvalues λ,λ⁻¹, where λ∈Q× and λ≠±1. Some prime p has v_p(λ)≠0; replace t by its inverse if necessary so λ is expanding p-adically. Choose a paired set z,τz neither of whose lines is the contracting eigenline of t (only one pair needs exclusion). Both primitive vectors have nonzero expanding component. Thus
    c_p(t^n v_z)=n v_p(λ)+O(1) → −∞,
    c_p(t^n v_{τz})=n v_p(λ)+O(1) → −∞,
where c_p(w)=min coordinate valuations. If w∈Q² is scaled to a primitive integer vector, the removed rational scalar has valuation c_p(w). Since det(t)=1, the primitive determinant of t^n z,τ(t^n z) consequently has valuation
    v_p(m)−c_p(t^n v_z)−c_p(t^n v_{τz}) → +∞.
This contradicts constant m. Hence every K point stabilizer is trivial. As N⊂K is regular and transitive, K=N: for k∈K choose n∈N with n x=k x, then n⁻¹k fixes x and is identity. This proves maximal NIU.

## 2. Generic all-word NIU extension over Q(t)

Set F=Q(t), equipped with the t-adic valuation, and take `g(t)=diag(t,1)` in GL₂(F). Conjugation by g(t) maps PSL₂(F) to itself. Define
    P(t)=⟨N, g(t) N g(t)⁻¹⟩ ≤ PSL₂(F).
Then P(t) is projectively isomorphic to N*N and is NIU.

Proof: work in the Bruhat–Tits tree of PGL₂(Q((t))). Let v₀=[Q[[t]]²] and v₁=g(t)v₀, adjacent vertices. The two vertex groups N and g(t)Ng(t)⁻¹ fix v₀ and v₁ respectively. Their actions on the link of their own vertex are identified with the regular action of N on P¹(Q), since the residue field is Q. Thus their stabilizers of the edge [v₀,v₁] are trivial, and each vertex group moves the edge to distinct edges for distinct elements.

The usual free-product Bass–Serre tree of N*N maps equivariantly to this Bruhat–Tits tree by sending the two initial vertices to v₀,v₁ and the initial edge to [v₀,v₁]. It is locally injective by the preceding free link action, hence globally injective and isometric on a tree. It follows that the natural map N*N→P(t) is injective: a kernel element fixes an edge of the embedded Bass–Serre tree, whose edge stabilizer is trivial. Every reduced word not conjugate into a factor acts hyperbolically in the free-product tree and therefore in the ambient tree. But projective unipotents are elliptic in this tree: conjugate to upper triangular unipotents, they can be rationally scaled into the local valuation ring. Elements conjugate into either factor are NIU by construction. Thus no nonidentity parabolic occurs in P(t).

Equivalent elementary ping-pong: the two half-trees separated by [v₀,v₁] are mapped by every nonidentity element of one vertex group from the opposite half-tree into its own half-tree, because the connecting edge is moved. The Bass–Serre local-injectivity argument additionally gives hyperbolicity of mixed cyclically reduced words, which is what all-word NIU requires (plain abstract free-product injection by itself is insufficient).

## 3. Every nontrivial rational specialization fails

For r∈Q×, let P(r)=⟨N,g(r)Ng(r)⁻¹⟩ in PSL₂(Q). If r≠±1, then P(r) strictly contains N.

Indeed, if g(r)Ng(r)⁻¹⊂N, the conjugate is transitive on P¹(Q), so (by regularity of N) it equals N. Therefore every conjugation by g(r)^n preserves N⊂PSL₂(Z), for n positive or negative. Choose a prime p with v_p(r)≠0. For any lift `A=[[a,b],[c,d]]∈SL₂(Z)` of an element of N, the conjugates have lifts `[[a,r^n b],[r^(-n)c,d]]`. Integrality up to the sign ±I for all n forces b=c=0. Hence all N elements fix a rational line, contradicting regular transitivity and nontriviality. Thus P(r)>N, and maximal NIU from §1 implies P(r) contains a nontrivial projective unipotent. In SL₂(Q) the square of a trace-minus-two parabolic lift is a nonidentity trace-two unipotent, so the same obstruction applies there. The exceptional values r=±1 need not be genuine enlargements and are not claimed.

For each individual nontrivial fixed generic word in the two factor embeddings of N, its matrix entries are Laurent polynomials in t. If its generic trace is not ±2, then the rational specialization trace is ±2 at only finitely many r. Mixed cyclically reduced generic words indeed have trace not ±2 by hyperbolicity, and conjugates of nontrivial factor elements have constant trace not ±2. Thus each finite list of nontrivial generic words passes NIU testing for all but finitely many rational r. Yet the countable union of these finite bad loci contains **every rational r≠0,±1**. This is an explicit instance where generic all-word NIU and finite-list rational specializations coexist with complete failure of all-word rational specialization.

## 4. Consequence already for finitely generated bases and bounded searches

Fix any finite set R⊂Q×\{±1}, and any finitely generated prescribed subgroup N_core≤N. For each r∈R choose one actual nontrivial parabolic word of P(r), which exists by §3, and retain the finitely many N elements appearing in that word. Let N₀ be generated by their union over r, together with generators of N_core (and, if desired, another two noncommuting elements of N). Then N₀ is a finitely generated NIU subgroup of PSL₂(Z), and
    P₀(t)=⟨N₀,g(t)N₀g(t)⁻¹⟩
is again generically NIU and isomorphic to N₀*N₀ by the same link-action argument (free link action suffices; transitivity is not used there). Nevertheless P₀(r) contains a nontrivial parabolic for every r∈R.

In particular for any prescribed rational parameter height bound B, with R the finite set of nonzero r of height ≤B other than ±1, there is a finitely generated NIU base containing any chosen finite integral Neumann core for which this entire bounded rational specialization search fails, despite the generic free-product extension being all-word NIU. This defeats a uniform rational search bound independent of the finite-stage base. It does NOT prove that any particular finitely generated base has no safe rational parameter beyond the chosen finite list. Nor does it prove an obstruction for locally dense perfect rational NIU groups: N has finite quotients as an integral modular subgroup and is not such a group.

## 5. Research consequence

The direct-limit counterexample programme cannot infer an actual rational NIU enlargement from a generic all-word NIU relative construction over Q(t), followed by avoidance of finitely many bad traces at each test. The obstruction is literal, not just cardinality rhetoric. To construct the missing subgroup, one would need a different global arithmetic certificate of NIU for each rational stage, capable of surviving the additional relations that kill finite quotients and pin characters. No such construction is obtained.

Primary group-theoretic background: Serre, *Trees*, free-product Bass–Serre tree and Bruhat–Tits tree of PGL₂ over a discretely valued field; Neumann subgroup existence and maximality are also proved explicitly in the cited branch notes. The argument above is independent of any unpublished claim or numerical search.
