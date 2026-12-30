# Fresh minimal support yields an actual free core; Hall index may grow

Assume the p-open L, exterior unboundedness, and additional no-finite-hitting-set branch. Shrink its compact p-open subgroup to a torsionfree principal congruence neighborhood if necessary. The no-hitting property persists since powers of a compact element enter any such neighborhood without creating new trace denominators.

## 1. An actual infinite-rank free fresh core

Given a fixed earlier finite set of primes P (outside p), choose a nonidentity b∈L(P) whose **matrix denominator support B** is inclusion-minimal among infinite-order elements of L(P). Such a finite nonempty B exists in the no-integral-trace branch; b may further be powered into arbitrarily deep congruence neighborhoods at P and p without losing minimal support.

Let L_B=L∩SL₂(Z[1/B]). For every infinite-order x∈L_B and q∈B, tr x is q-nonintegral. Otherwise x has compact cyclic closure at q, and a nonzero power is integral there, without acquiring any other denominator prime. Its matrix support would be contained properly in B and it would still lie in L(P), contradicting minimality.

Thus L_B is discrete at every q∈B: its intersection with any compact open vertex stabilizer is trivial, since it is torsionfree and every nonidentity element is hyperbolic there. Its action on a q-tree is free and type-preserving, so L_B is a free group.

If P includes the denominators outside p of a fixed finitely generated Zariski-dense subgroup E≤H, then L_B is Zariski-dense. Choose e∈E moving both eigenlines of b away from b's pair (algebraic escape in ZD E). A sufficiently high power b^M is deep enough at all earlier denominator primes and p that e b^M e⁻¹ lies in L_B. The two conjugate semisimple elements have disjoint eigenline pairs and infinite order, so generate a Zariski-dense subgroup (not finite, reducible, or torus-normalizing).

L_B is commensurated by H, by the compact-open intersection argument at all primes outside B and p. Its minimal subtree at each q∈B is invariant under H_q (finite-index subgroups preserve the same minimal subtree), hence under the dense H_q closure, and equals the full tree. If L_B were finitely generated, its free action on its minimal tree would have finite quotient graph (finite core), so it would be a uniform lattice in SL₂(Q_q). The dense commensurator criterion would then make it arithmetic. An arithmetic lattice in a single nonarchimedean SL₂ has compact archimedean factors, so adjoint traces of a finite-index arithmetic subgroup are bounded at every archimedean embedding of its defining number field. Here the adjoint traces are rational, so those archimedean values equal the same rational numbers and are bounded in the actual real inclusion. A rational Zariski-dense subgroup cannot have bounded real adjoint traces: |tr g|²=tr Ad(g)+1, and the trace Gram-basis argument bounds all matrix entries from bounded traces. A bounded subgroup of SL₂(R) is conjugate into SO(2), impossible for a ZD subgroup. Thus L_B has infinite free rank.

This strengthens the fresh-support Schottky web: one can work in an actual infinite-rank free residual subgroup at a fresh minimal support, rather than just a free finite subset of an unknown residual group.

## 2. Fixed-witness powered web and exact Hall index obstruction

In any free group F with basis elements b,e, put
```
S_M=⟨b,e b^M e⁻¹⟩     (M≥1).
```
If J≤F has finite index and S_M is a free factor of J, then [F:J]≥M.

Indeed b acts on the finite coset space with a cycle through the e-coset of length r≤[F:J]. Since e b^M e⁻¹∈S_M≤J, r divides M, and e b^r e⁻¹ belongs to J. Its M/r-th power belongs to S_M. A free factor is root-closed in its ambient free product: an element outside the factor cannot have a nonzero power in the factor, by reduced normal form. Hence e b^r e⁻¹∈S_M. But free product normal form in ⟨b⟩*⟨e⟩ (and the other basis letters) shows this requires M|r: every e-sandwiched b-block in a reduced word of S_M has exponent a multiple of M. Therefore r=M and the claimed index bound follows.

Thus Hall extension of powered conjugate patterns, even with the original witness b retained unpowered, can genuinely require arbitrarily large index. Inducing a fixed small representation from such a virtual free-factor subgroup does not furnish a bounded-degree representation as the clearing exponents grow. This is a concrete obstruction to that direct fixed-witness method, not a proof that every possible extension requires high degree.

## Scope

These facts strengthen the free-core geometry under the no-finite-hitting-set hypothesis. They do not give a fixed-witness deformation across arbitrary H relations, nor the actual short projective collision requested in the word-length problem. In particular generic fresh-support webs remain free and hyperbolic and cannot supply the missing collision without an additional exact relation.