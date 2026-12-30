# Vanishing of invariant virtual characters of the residual group

2026-12-30. This note follows ad74be6 (bounded normal generation by residual congruence subgroups). It proves that a homogeneous quasimorphism on a perfect hypothetical H cannot restrict to a nonzero ordinary homomorphism on A. More generally, every real virtual character of A invariant under all H-commensurations extends to H. This strengthens the previous sufficient criterion "quasimorphism bounded on A", but does not construct a quasimorphism or close the Springer gap.

Let H,A,S be as in ad74be6 and set G=∏'_{q∉S}SL₂(Q_q), K=∏SL₂(Z_q), with H dense in G, A=H∩K dense in K. We use perfectness only in the corollary; absence of finite quotients alone is not equated with perfectness.

## 1. Claim

Suppose χ:A→(R,+) is a homomorphism satisfying

χ(h a h⁻¹)=χ(a) whenever h∈H and a∈A∩h⁻¹Ah.

Then **χ extends to a homomorphism H→R**. In particular it vanishes if H is perfect (or has no nontrivial real homomorphism).

We prove this with an auxiliary Schlichting completion and an elementary compact-averaging splitting argument, not a finite-index transfer. The kernel of χ may have infinite index in A.

## 2. The kernel B and compact congruence image

Put B=ker χ. It is normal in A and commensurated by H: for a in the finite-index intersection A∩h⁻¹Ah, virtual invariance says a∈B iff h a h⁻¹∈B. Intersecting B with that finite-index subgroup therefore gives the required finite mutual indices.

The closure of B in K is open. Indeed it contains closure([K,K]) because [A,A]⊂B and A dense in K. For each q≥5, SL₂(Z_q) is perfect: choose a unit u with u²−1 a unit; commutation with diag(u,u⁻¹) gives every upper and lower elementary matrix, and elementary matrices generate SL₂(Z_q) by local Gauss decomposition. At q=2,3 choose a unit u with r=v_q(u²−1) finite. Commutators yield E(q^r Z_q) and F(q^r Z_q), and these generate a subgroup containing K_q(2r). Indeed for a∈1+q^(2r)Z_q choose x=q^r, y=(a−1)/x; the identity E(x)F(y)E(−x/a)F(−ay)=diag(a,a⁻¹) has all parameters in q^r Z_q. Together with Gauss decomposition of a matrix congruent to identity at depth 2r this proves the assertion. The closure of [K,K] therefore contains the product of all K_q for q≥5 and deep compact opens at 2,3 if present (first take finitely supported elements and then closure).

Thus B has open compact image under the complementary congruence topology even if its abstract index in A is infinite.

## 3. A central discrete real-character kernel

Use the coset completions G_B,G_A as in ad74be6, now allowing B infinite index in A. The base-coset stabilizer closure(B) in G_B is compact open because B is commensurated. The partition of H/B into blocks by H/A remains preserved under closure even if the blocks are infinite, since preservation of the equivalence relation in both directions is a closed condition on permutations. The induced continuous map π:G_B→G_A has preimage of the base block stabilizer exactly closure(A): that stabilizer is open-and-closed and meets dense H in A. We do not claim closure(A) compact.

The image π(closure(B)) is the closure of B in G_A, compact open by §2 (G_A is the image quotient of G acting on G/K). Thus π is open on its compact open subgroup and by translation open everywhere; its image is an open subgroup containing the dense image of H, hence all of G_A. The kernel N lies in closure(A); N₀=N∩closure(B) is compact open in N.

Since B normal in A, closure(B) is normal in closure(A) (normalizer of a closed subgroup is closed), and

closure(A)/closure(B) ≅ A/B,

a discrete torsionfree abelian group identified via χ with a subgroup of R. Here A is dense in closure(A), so maps surjectively onto that discrete quotient, and its kernel is exactly B since the base-coset stabilizer intersects H in B.

It follows that N/N₀ embeds in A/B and is a discrete torsionfree abelian group. For any g∈G_B, gN₀g⁻¹ is compact in N (N normal), so its image in the discrete torsionfree group N/N₀ is finite, hence trivial. This proves N₀ normal in G_B.

Let E=G_B/N₀ and D=N/N₀. We have

1→D→E→G_A→1,

with D discrete and a character j:D→R induced by the continuous homomorphism closure(A)→closure(A)/closure(B)→R.

Moreover D is **central in E**. For n∈N, h∈H, choose a_i∈A tending to n in G_B. Then π(h a_i h⁻¹)→1, so for large i this projection is in the open compact base stabilizer of G_A; hence h a_i h⁻¹∈A. By virtual invariance χ(h a_i h⁻¹)=χ(a_i). Taking limits under the continuous homomorphism on closure(A) gives equality on hnh⁻¹ and n. Its kernel inside N is N₀, proving centrality under H. Density of H and closedness of N₀ prove centrality under all G_B.

## 4. Extending the central character over compact quotients

General elementary fact. For a central extension E_C→C with discrete kernel D, where C is compact totally disconnected and the quotient map is open, any homomorphism j:D→R extends uniquely to a continuous homomorphism f_C:E_C→R.

Proof: discreteness of the kernel gives a sufficiently small open neighborhood V of identity whose pairwise differences avoid D\{1}. The quotient map is injective on V and open, hence a homeomorphism onto its open image. Translating gives local continuous sections. Compactness and the clopen basis of C give a finite clopen partition refining such neighborhoods, and hence a global continuous section s:C→E_C. Normalize nothing (a constant section offset is harmless). Define continuous bounded real cocycle

c(k,l)=j(s(k)s(l)s(kl)⁻¹).

The central extension identity gives c(k,l)+c(kl,m)=c(k,lm)+c(l,m). Put b(k)=∫_C c(k,l) dl using normalized Haar. Invariance yields c(k,l)=b(k)+b(l)−b(kl). Then

f_C(d s(k))=j(d)+b(k)

is a continuous homomorphism extending j (at k=1, cocycle/section normalization cancels; alternatively choose s(1)=1). Uniqueness follows because the difference of two extensions descends to a continuous homomorphism compact C→R, necessarily zero.

The quotient E→G_A above is open with discrete kernel, so the fact applies to the preimage of every compact local vertex stabilizer and to the preimage of the adelic compact K-image.

## 5. Extension across rank-one local factors and restricted products

The action kernel of G on G/K is the product of its local centers: at a single factor, an element fixing every even Bruhat–Tits vertex fixes the odd vertices too (unique paths between adjacent even vertices), and hence fixes the entire boundary P¹(Q_q), so is scalar. Conversely the centers act trivially. Thus G_A is the restricted product of PSL₂(Q_q), outside S, relative to the images of the local compact opens.

Each local projective group L_q=PSL₂(Q_q) is the amalgam of its two compact vertex stabilizers along their common edge stabilizer. This is the elementary tree normal-form presentation: the action preserves parity and is transitive on edges, with the two endpoint stabilizers transitive on incident edges; alternating reduced words in the two stabilizers move the base edge along a nonbacktracking path, and edge connectivity gives generation. In a central extension of L_q by D, the preimages of these compact stabilizers likewise amalgamate along the preimage of the edge stabilizer: they generate (their projections generate and each contains D); any alternating reduced word outside the preimage edge subgroup projects to a reduced word, hence cannot supply a further relation.

By §4 the character j extends uniquely over each compact vertex preimage; they agree on the edge preimage by uniqueness there. The amalgam yields a continuous homomorphism f_q on the preimage E_q of L_q, extending j. Continuity follows already on the open vertex preimage. This extension is unique because the difference would descend to a continuous homomorphism PSL₂(Q_q)→R, necessarily zero: each elementary root group lies in the union of conjugates of a compact root subgroup (diagonal scaling), on which such homomorphisms vanish, and roots generate.

Preimages E_q,E_r for distinct primes commute: their commutator lies in the central D, and for fixed member of one preimage the commutator is a homomorphism on the other killing D, hence descends continuously to L_r→D. This is trivial since the local group has no nontrivial continuous discrete quotient (root generation, as in ad74be6). Therefore on the preimage of the finitely supported product of local factors one defines a homomorphism f_fin by summing f_q over finitely many factor lifts. The sum is well-defined: changing a decomposition only shifts central D-elements among factors, whose total product is identity and total j-value zero.

The compact-image subgroup K_A in G_A likewise has an extension f_K by §4. It agrees with f_fin on their intersection, since both give the same unique extension over each compact local subgroup. Explicitly an element of that intersection projects to finitely many integral local factors and can be decomposed into their lifts and a central D-element, on all of which the two agree.

Finally every element of E decomposes as x y, with x in the preimage of the finite-supported product and y in the preimage of K_A (restricted-product decomposition, both contain D). Set f(xy)=f_fin(x)+f_K(y). This is well-defined by agreement on the intersection, and multiplicative: K_A normalizes the finite-supported product, preserving each local factor under conjugation; by uniqueness of f_q, conjugation by any lift of K_A leaves f_q unchanged (both homomorphisms extend j). Thus f_fin is invariant under that conjugation. Continuity follows on the open preimage of K_A.

This yields a continuous homomorphism f:E→R extending j. On the preimage of K_A, namely closure(A)/N₀, the original character induced by χ is already a continuous extension of j, so it equals f_K by uniqueness in §4. Restricting f along H→G_B→E therefore extends the original χ, completing §1.

## 6. Consequence for homogeneous quasimorphisms

Let q:H→R be a homogeneous quasimorphism (finite defect; homogeneous for integer powers). It is conjugacy invariant. Suppose q|_A is an ordinary homomorphism. Then χ=q|_A satisfies the virtual invariance condition of §1. Since a Springer H has trivial abelianization (unique one-dimensional complex representation), χ=0. More generally it suffices that H admits no nontrivial real homomorphism; the earlier no-finite-quotients hypothesis alone need not exclude homomorphisms into divisible abelian groups.

By ad74be6, H is normally generated by at most five conjugates of A (take U=K in the congruence-open case). Every such factor has q-value zero. Thus |q(h)|≤4 defect(q) for every h. Homogeneity then forces q=0.

**Every nonzero homogeneous quasimorphism on a perfect hypothetical H would have to restrict to a genuinely nonadditive quasimorphism on the residual p-discrete virtually free A.** It cannot be bounded on any finite-index subgroup of A (as already follows directly from homogeneity), and even the weaker condition of being additive on A is now excluded.

One potential source is a bounded Euler/rotation class from the real projective action. A torsionfree finite-index subgroup of A is free, so an ordinary central extension can split there; however choices of lift under H-commensuration can differ by homomorphisms on overlap subgroups. The argument above only treats an already invariant virtual character, not the cohomological obstruction to choosing invariant lifts. It supplies neither a homogeneous quasimorphism on H nor one with additive restriction to A. A nonzero restriction to A with genuine defect is not contradicted.

Thus this is a necessary condition and new extension theorem, not a proof of NIU or a claim that scl of H vanishes identically.


## 7. Actual virtual characters on any finite-index subgroup

The extension theorem also applies to a character defined on any A₀≤A of finite index, not just all of A. Suppose χ₀:A₀→R is invariant on A₀∩h⁻¹A₀h for every h∈H. Take the finite-index normal core C of A₀ in A. The restriction to C is invariant under A-conjugation. Choose representatives t₁,...,t_m for C\A, writing t_i a=c_i(a)t_{σ_a(i)} with c_i(a)∈C. The transfer average

χ_A(a)=(1/m)∑_i χ₀(c_i(a))

is a homomorphism by the permutation/cocycle multiplication identity for c_i(ab). It agrees with χ₀ on C by A-conjugacy invariance; it agrees on A₀ since every element of A₀ has a positive power in C, and both homomorphisms take values in torsionfree R. For a∈A∩h⁻¹Ah, choose a power a^n∈A₀ with h a^n h⁻¹∈A₀ by finite index. The original virtual invariance then gives χ_A(hah⁻¹)=χ_A(a). Apply the theorem above.

Hence the space of invariant virtual real characters, allowing arbitrary finite-index domains in A, identifies with Hom(H,R). (Injectivity of restriction follows from normal generation by A, or its finite-index congruence width; an ordinary homomorphism vanishing on A vanishes on all conjugates.) In particular it is zero for Springer H.

A direct seminorm consequence of the uniform congruence width, independent of this extension proof, is that any conjugacy-invariant subadditive seminorm ν:H→[0,∞) continuous at identity for the complementary adelic topology must vanish identically: every deep A∩U has sup ν arbitrarily small, and the universal width five gives ν(h) at most five times that sup. This does not apply to arbitrary conjugacy-invariant norms, nor to p-local translation lengths (which are not subadditive in general).
