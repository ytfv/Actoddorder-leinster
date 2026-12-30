# Virtual rank-two representations: trace dependence and abstract completion rigidity

In the central p-open-core setting of the topology note f86cd7e263df0bcc38d73f7462a185f00bb4de71, let L_n≤SL₂(Q) be dense in the compact open U_n≤SL₂(Q_p), and suppose the natural complex projective inclusion i is Zariski dense. The desired exotic virtual Zariski-dense PSL₂(C) class must not be obtainable from a natural trace substitution or from ANY abstract representation of U_n, even a discontinuous one.

## 1. Algebraic independence of genuinely nonstandard traces

Let σ:L_n→PSL₂(C) be Zariski dense. Consider the algebraic Zariski closure of the paired map (i,σ) in PSL₂(C)×PSL₂(C). Its projections are surjective: images of algebraic-group homomorphisms are closed, and both images of L_n are dense.

Algebraic Goursat for the centerless simple group PSL₂ gives either the full product or the graph of an algebraic automorphism. Indeed the two supported normal kernels are algebraic normal subgroups of the simple factors, hence trivial or full; trivial kernels make both projections isomorphisms in characteristic zero. Every algebraic automorphism of PSL₂(C) is inner, so the graph case means σ is conjugate to the natural representation.

Otherwise the paired image is dense in the full product. The projective trace-square function τ([M])=tr(M)²=tr(Ad[M])+1 is a regular nonconstant function PSL₂→C. Hence no nonzero polynomial F(τ(i(ℓ)),τ(σ(ℓ))) vanishes on every ℓ: it would vanish on the full product, whose two trace functions have dense independent ranges. This persists upon restriction to a finite-index core, since the full product is connected. In particular a polynomial or rational-function substitution of natural traces cannot give a nonstandard ZD class. This also applies to tuples/word trace polynomial identities: the paired tuples have dense image in the product of the appropriate powers of PSL₂, so a proposed cross-dependence has to be an identity on the full product.

If σ coincides with the natural class on any finite-index core, then it coincides on all of L_n by uniqueness of the projective intertwiner on the dense common core. Similarly an a-intertwiner for an already natural restriction is forced to be the natural a (conjugated): changing only the eigenvalue of a or its implementing conjugation cannot create an exotic extension.

## 2. Abstract representations of compact open SL₂(Q_p) into PSL₂(C)

**Theorem.** Let U≤SL₂(Q_p) be compact open and ρ:U→PSL₂(C) an abstract Zariski-dense homomorphism; no continuity assumption. On a sufficiently deep principal congruence subgroup K_m≤U, ρ is conjugate to entrywise application of a field embedding φ:Q_p→C, projectivized. In particular its restriction to rational matrices of K_m is natural up to conjugation.

Proof. Let I=p^m Z_p, choose m≥2 with K_m≤U, and denote upper/lower elementary matrices by E(x),F(y), x,y∈I, and diagonal D(t)=diag(t,t^-1), t∈1+I. Every element of K_m has Gaussian decomposition F(c/a)D(a)E(b/a) because its top-left entry a lies in 1+I. Thus these root and diagonal groups generate K_m. Every deeper K is finite-index in U and has Zariski-dense image (a connected algebraic group is not a finite union of proper closed cosets).

**Both root images are infinite.** If ρ(E(I)) finite, its kernel contains p^r Z_p for some r≥m: if N annihilates the finite image, NI=p^(m+v_p(N))Z_p, since units preserve I. For x,y∈p^r Z_p use the exact Gauss identity

 E(x)F(y)=F(y/(1+xy)) D(1+xy) E(x/(1+xy)).

Both E terms are killed, so the image of D(1+xy) lies in the abelian lower-root image. Every t∈1+p^(2r)Z_p has form 1+xy with x,y∈p^rZ_p, and hence the entire deeper K_(2r) image is contained in that abelian subgroup. Contradiction to density. The lower case is symmetric.

**Both infinite root images are unipotent.** An infinite abelian subgroup of PSL₂(C) lies in a torus or unipotent group (centralizer of a regular semisimple element or unipotent; an abelian group of involutions is finite). If the upper image lies in a torus, its closure is that torus. The images of D(t) normalize it, since t²I=I. Choose a fixed t that is a square in 1+I with t²≠1 (e.g. (1+p^m)²); its Weyl action is trivial, since the torus normalizer quotient has order two. Therefore ρ(E((t²-1)x))=1 for all x∈I. This is an open additive subgroup, making the upper image finite, contradiction. Likewise for lower.

Their unipotent fixed points must be distinct, otherwise the diagonal image normalizes that same unipotent subgroup and the whole K_m image lies in a Borel. Conjugate them so

 ρ(E(x))=E(f(x)),  ρ(F(x))=F(g(x))

projectively, with nonzero additive maps f,g:I→C. The diagonal image preserves each of the two fixed lines, hence is diagonal, scaling upper root parameters by κ(t)∈C× and lower by its inverse. It follows

 f(t²x)=κ(t) f(x),   g(t²x)=κ(t) g(x)

(the second comes by rewriting lower conjugation with t^-2). Extend each additive map uniquely Q-linearly to Q_p by multiplying an argument by a sufficiently large p-power and dividing the image by the same integer. The identities persist on Q_p.

For c=p^m and any u∈Z_p, subtract the identities with t=1+cu and t=1-cu, using the difference of squares 4cu. This yields

 f(ux)=φ(u)f(x),  g(ux)=φ(u)g(x), where
 φ(u)=[κ(1+cu)-κ(1-cu)]/(4c).

Since f is nonzero, its additivity and the multiplicative scalar identity imply that φ is additive and multiplicative on Z_p with φ(1)=1. It is injective (extends to the fraction field Q_p, since φ(p)=p≠0) and fixes Q. Consequently f(x)=c_f φ(x), g(x)=c_g φ(x) for nonzero constants c_f,c_g, and κ(t)=φ(t)² on 1+I.

Apply ρ to the Gauss identity above. The upper-left entry on the left is 1+c_f c_g φ(xy), which cannot vanish because the right side has Gaussian diagonal. Equality in PSL₂ implies equality of its square with the diagonal scaling parameter:

 (1+c_f c_g φ(xy))²=κ(1+xy)=φ(1+xy)²=(1+φ(xy))².

Varying x,y gives infinitely many φ(xy), so equality of polynomials forces c_f c_g=1. A projective diagonal conjugation scales c_f to 1 and hence c_g to 1. The diagonal images also then agree projectively with D(φ(t)). Generation via Gaussian decomposition proves the theorem.

This is an elementary rank-two proof specifically for compact open subgroups: no appeal to abstract continuity, the higher-rank Borel–Tits theorem, or any presumed extension of σ across a dense subgroup is made.

## 3. Consequences for the virtual target

If a Zariski-dense representation on the rational core L_n extends ABSTRACTLY to U_n, then the extension is Zariski dense and by the theorem its restriction to the finite-index rational core L_n∩K_m is natural (φ fixes every rational entry). Its virtual class is therefore standard. Thus an exotic a-fixed virtual representation would have to fail abstract extendability to the p-completion, not merely fail ordinary continuity.

Likewise no exotic virtual class can arise from a continuous same-p local projective representation followed by a field embedding into C: continuity and completeness extend it to U_n, and the theorem applies. A different-prime local completion cannot give a nontrivial ZD abstract representation even before restriction: if the projective image lay in PSL₂(Q_q) after conjugation, the trace-square identities for E(x)F(y) and E(-x)F(y) recover 8φ(xy) as their difference, hence φ(Q_p)⊂Q_q. For p≠q this is impossible: choose a rational integer a that is a square in Q_p but a nonsquare unit in Q_q via CRT/Hensel (use a≡1 mod8 at p=2 or nonsquare mod8 at q=2). Any field embedding fixes Q and preserves squares. This observation uses the theorem over C with any chosen embedding of Q_q into C, which exists as an abstract characteristic-zero field embedding.

The theorem does NOT extend an arbitrary representation of the dense rational subgroup L_n to U_n: L_n contains no nonidentity unipotents in the NIU branch, so the root-group identities used inside U_n are unavailable inside L_n. Nor does it show a nonstandard a-fixed virtual class exists. It precisely rules out the natural algebraic trace substitution and compact-completion routes to constructing one.


## Overlap group-ring version

On ANY finite-index core C of L_n, use the honest adjoint representations τ_i=Ad∘i and τ_σ=Ad∘σ in dimension three. Pick c₁,…,c₉∈C whose natural adjoint matrices form a Q-basis of M₃(Q), possible by Zariski density and Burnside. For every c∈C there are unique rational coordinates r_j(c) with

 τ_i(c)=Σ_j r_j(c) τ_i(c_j).

If τ_σ preserves all these particular additive relations, define a complex-linear map M₃(C)→M₃(C) by sending the basis τ_i(c_j) to τ_σ(c_j). The relations make it send every τ_i(c) to τ_σ(c); since those matrices span and their products remain in the represented group, it is a unital algebra homomorphism. Simplicity and equal dimension make it an automorphism, hence inner by Skolem–Noether. The resulting adjoint equivalence normalizes the dense adjoint PSL₂ image, giving standard projective σ as in the topology lemma.

Conversely a nonstandard Zariski-dense σ must violate at least one such rational additive relation with at most ten group terms on EVERY common finite-index core. Indeed the paired group algebra generated by (τ_i(c),τ_σ(c)) is the full M₃(C)⊕M₃(C): it projects onto both simple matrix algebras, and a proper subdirect product would be the graph of an algebra automorphism, giving the excluded adjoint equivalence. Therefore the kernel of natural evaluation on C[C] maps surjectively onto M₃(C) under σ evaluation. In this precise sense an exotic virtual class must break the natural rational overlap additive identities, not just select another eigenvalue or conjugation of their images. No method of producing a suitable independent, a-fixed quotient of this group ring has been established.
