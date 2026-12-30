# Hostile saturation example and simultaneous group-algebra saturation

30 December 2026. No resolution of the final representation-theoretic gap.

## 1. Full saturation without a unipotent

There exists a subgroup H of SL2(Q) such that

    sum_{h∈H} Z h = M2(Q),   sum_{h∈H} Z(h-I) = M2(Q),

but every nonidentity element is hyperbolic in SL2(R), so no trace-two nonidentity element and no UnitPair exist. This disproves the tempting ring-saturation-to-multiplicative-witness inference in isolation. H is free of countably infinite rank; it has finite quotients and does not satisfy Springer's uniqueness hypothesis.

Construction: select pairwise disjoint nondegenerate closed intervals A_p,B_p on RP¹ for each rational prime p (all inside a small affine chart, so there is a common point outside). Choose rational projective points a_p,b_p in their interiors and P_p in GL2(Q) with respective first and second column lines a_p,b_p. Put

    h_p = P_p diag(p^{N_p},p^{-N_p}) P_p^{-1}.

Fix each large positive integer N_p so h_p maps RP¹ minus the interior of B_p strictly inside A_p and its inverse maps RP¹ minus the interior of A_p strictly inside B_p. Such N_p exists by uniform convergence on the complementary compact sets to the attracting projective fixed point. Set H=<h_p:p prime>.

Ping-pong proves this is a free group. More explicitly every nonempty cyclically reduced word w in oriented generators sends the closed attracting interval of its first letter strictly into its own interior; w^{-1} does the same for the attracting interval of its inverse first letter, disjoint from the former by cyclic reduction. The intermediate value theorem gives two distinct real fixed lines of w. It cannot be scalar because strict inclusion would then fail. Consequently |tr(w)|>2; conjugacy to a cyclically reduced word proves it for every nonidentity element.

Write R=sum Z h. Cayley-Hamilton gives h_p+h_p^{-1}=(p^{N_p}+p^{-N_p})I. Multiplying by p^{N_p-1} and subtracting p^{2N_p-1}I puts (1/p)I in R, for every prime p. Thus R is a Q-algebra. In a rational eigenbasis of h_2 it contains both diagonal projectors by rational linear combination of I,h_2. In that basis h_3 has both off-diagonal entries nonzero, since its fixed lines differ from both fixed lines of h_2. Sandwiching h_3 between the projectors and dividing by those nonzero rational entries gives both off-diagonal matrix units. Hence R=M2(Q). The additive span J of h-I is a two-sided ideal of R, nonzero, so J=R. QED.

The group is even real discrete: choose the common outside point with a neighborhood outside every selected interval. Every nontrivial reduced word sends that point inside one generator interval. Identity is thus isolated in H's projective topology. This example does not satisfy the density or no-finite-image conclusions of the true Springer reduction, and is not a counterexample to the original problem. A unipotent-free Zariski-dense subgroup with no nontrivial finite quotients would be a counterexample to the stronger McKay–Serre question, so cannot be assumed to exist.

## 2. Simultaneous saturation across symmetric powers

There is a stronger additive consequence of the true hypotheses, still not a multiplicative bridge. Let H≤SL2(Q) be Zariski dense with no finite quotients, and choose any finite list of pairwise distinct positive integers n_i≥2. Let rho_i=Sym^{n_i-1} be the rational irreducible modules and set

    R=Z-span{(rho_i(h))_i : h∈H} ⊂ product_i M_{n_i}(Q).

Then R=product_i M_{n_i}(Q), as does its augmentation-difference ideal J=Z-span{(rho_i(h)-I)_i}.

Proof: the rational algebra QR projects onto every full matrix factor, by absolute irreducibility (Burnside theorem after scalar extension). A subdirect product of pairwise nonisomorphic simple matrix algebras is their full product: induct on the number of factors, using the kernel of projection onto the earlier factors as an ideal of the final simple factor; if that kernel is zero, the last factor is a quotient of the preceding product, necessarily isomorphic to one of its simple factors, contrary to pairwise distinct n_i. Thus QR is the full product. QJ is an ideal and projects nontrivially onto every simple factor (each rho_i nontrivial), hence QJ=QR; some nonzero integer m times the identity tuple belongs to J.

R/p^kR is finite by the bounded rational additive rank argument in springer-1979-integral-group-algebra-saturation.md. Reduction of H has trivial image, so J⊂p^kR for all p,k. The mI element yields (1/p)I via Bezout exactly as in the original proof; R is a Q-algebra, so equality. J, a two-sided ideal nonzero on each factor, is then the full R. This establishes simultaneous arbitrary matrix targets, and in particular arbitrary rational tuples of character differences, in integral combinations of group elements, not a single group member.

A variant retaining the trivial representation and exact augmentation yields Z×product_i M_{n_i}(Q): first note QJ={0}×product matrices; choose m e in J for e=(0,I,...,I). Dividing m e by full powers of primes dividing m produces all coprime-to-one-prime multiples m/p^{v_p(m)} e in R. Their integer span contains e, after which Bezout using m e/p^k gives e/p in R for every prime p. Hence QR on nontrivial coordinates lies in R, and the trivial coordinate of R is integral. The difference ideal is the entire nontrivial block. In particular one can represent any nontrivial-block tuple by a formal integral sum with coefficient sum exactly zero.

## 3. Limits on a finite character rigidity repair

Finite-window rigidity constrains the trace of actual homomorphisms out of a finite overgroup, not images of arbitrary group-ring units. A linear combination of actual group elements mapping to a unipotent matrix gives a preimage in ZH but no group element; even unit determinant in the representation does not show invertibility of its group-ring preimage. The Schottky example proves precisely that the obstacle persists with the entire augmentation ideal saturated. Simultaneous saturation is a necessary restriction on a true hypothetical H, but no method to turn its formal sums into a single nonidentity trace-two group element has been found.

Latest quotient branch CI checked at commit f3ffbb7a…; quotient and spectral interpolation workflows were both in progress, no compilation claim. Translation branch is divergent; neither core Lean file is edited here.
