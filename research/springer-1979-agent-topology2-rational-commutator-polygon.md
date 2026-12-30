# Actual rational fixed-witness commutator polygon

This combines the unconditional [common-base sparse-pivot sieve](springer-1979-agent-topology2-cyclic-sparse-pivot-sieve.md), fixed-form splitting/spare-prime lemma, and growth2's [Nielsen/S-unit commutator polygon](springer-1979-agent-growth2-fixed-witness-commutator-polygon.md) (commit 60a1581c, consult that commit for the exact filename). It gives actual rational finite polygon Plücker patterns while keeping the whole infinite cyclic slice deformation. It does not yet extend over all H-relations.

Assume the fixed actual h is an infinite-order commutator h=[a,b] with ⟨a,b⟩ Zariski-dense and has the full Lucas-independent cyclic deformation to trace τ>2 transcendental. In the NIU case growth2's argument chooses Nielsen-related a,b and N so that
```
A = a b^N,  B = a b^(N+1),  c=aba⁻¹=hb,
E_N={h^m:m∈Z} ∪ {A,B,c}.
```
The actual nontrivial relative elements, up to inverse, come in h^j, F_k=h^k b, and R_(m,ε)=h^(−m) a b^(N+ε) for ε∈{−1,0,1}. The ESS uniformization establishes distinct torus labels for all distinct fixed/moving relatives (except literal repetitions or inverse), no overlap with the h-torus. The exact polygon relations
```
A⁻¹ B=b,  B⁻¹ c=A⁻¹,  c⁻¹ h=b⁻¹
```
are preserved by the word identities in any target pair.

Fix any finite exponent set J⊂Z containing 0,1, and finite polygon vertex set E_J={h^m:m∈J}∪{A,B,c}. Include h itself as an anchor determinant form and choose one representative for each distinct non-h torus among all relative differences in this finite table.

Choose distinct sufficiently large odd-rank spare primes splitting those fixed forms (the fixed-form splitting lemma applies, including to h); apply the sparse-pivot sieve to obtain a **single actual rational nonzero v**, and independent multiplicative weights on the entire list, including its h-anchor. All Lucas values U_m(t) remain sent to U_m(τ), for every m, not just those in J. Thus we may prescribe the nonzero value for the h-anchor too, for example 1.

Choose target matrices a',b' with commutator h' of trace τ and generic remaining two trace coordinates algebraically independent over Q(τ). Their three free-pair trace coordinates are algebraically independent over Q by the Fricke equation and transcendence of τ. Consequently no nonscalar desired free word becomes scalar (its trace polynomial is not identically ±2). Choose target vector v' avoiding every eigenline in this finite list and scale it so det(v',h'v') matches the prescribed h-anchor. Use target polygon
```
A'=a'b'^N, B'=a'b'^(N+1), c'=a'b'a'⁻¹=h'b',
{h'^m:m∈J}∪{A',B',c'}.
```
Prescribe independent mixed determinant values to match every distinct torus label in the target. All repeated labels are literal equality/inverse, automatically respected by target word identities and oddness. On the h-torus determinant ratios are exactly U_j(t), sent to U_j(τ), so consistent there as well. The sparse sieve gives one odd multiplicative φ realizing these weights with no recursive Lucas pivot interference.

Therefore for every finite J the *actual rational* orbit vectors y_x=xv, x∈E_J, have a genuine rank-two twisted alternating Gram matrix with the prescribed nonstandard commutator trace in the target polygon. All mixed Plücker equations for that finite set hold. In particular this includes the finite polygon encoding the actual equality [A,b]=h, even if the given pair a,b has additional relators in H.

The assertion is finite mixed interactions, with the entire cyclic recursion maintained. It is not one rational v and φ meeting infinitely many mixed differences simultaneously. For arbitrary finite H tables there are additional repeated torus labels and word relations. The genus-one polygon alone does not establish a representation of its actual subgroup or of H. No actual determinant-zero collision or nonidentity unipotent is proved.
