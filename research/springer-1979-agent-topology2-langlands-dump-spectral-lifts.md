# Conditional Langlands dump and thin-cover spectral transfer

30 December 2026. The nonidentity-unipotent gap is not solved. This note audits the actual external public source `constantterm/gln`, `Challenge.lean`, blob 5fce885445240d6c0f0cdb621c71ea8cbc56a400, and identifies an exact spectral obstruction for the present Springer problem, even granting the conjectural automorphic assertions.

## Formal scopes

* [Results.ramanujan_selberg and ensuing results](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37621-L37645) are declarations ending in `sorry`; the source is a challenge statement, not a proof.
* [Model.Ramanujan](https://github.com/constantterm/gln/blob/main/Challenge.lean#L23632) quantifies over representations `Rep F n` with `Cuspidal` and `Unitary` hypotheses, asserting temperedness and modulus-one Satake parameters. It is not about finite-dimensional representations of an arbitrary subgroup of rational points.
* [Congruence.Selberg](https://github.com/constantterm/gln/blob/main/Challenge.lean#L30940-L30958) requires `IsCuspForm`, whose fields include invariance under a nonzero congruence level and cusp integrals. The real-place lower bound additionally requires nonzero form and fixed compact type. For rank 2 the displayed bound is 1/4. [Hyperbolic.real](https://github.com/constantterm/gln/blob/main/Challenge.lean#L30998-L31006) allows a holomorphic weight exception; the [rational classical model](https://github.com/constantterm/gln/blob/main/Challenge.lean#L31100-L31132) explicitly imposes Gamma_0(N) modularity. "Cuspidal form" in these definitions is not a group containing a cusp stabilizer.
* [Chevalley.Space/InSpectrum](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37343-L37365) is precisely G(A_E)/G(E), with full rational points in the denominator. Joint spherical eigenvalue approximation is in L² for an invariant probability measure.
* [Split.Space/InSpectrum](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37444-L37467) is the same full-rational quotient. Sigma-finiteness in its measure hypotheses does not quantify over arbitrary homogeneous spaces.
* [Arthur](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37469-L37478) constrains Satake parameters of those spectra to an Arthur form. [GenericIwahoriTemperedness](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37556-L37571) further assumes irreducibility, weak inclusion in that space, genericity (Whittaker functional), and an Iwahori-fixed vector. [Results.arthurForm and genericTempered](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37773-L37779) are also `sorry`.

## Why factorization does not transport spectral estimates

Suppose H is a hypothetical rational NIU subgroup and has full complementary adelic density outside finite S. With Gamma=SL₂(Z[1/S]) and Lambda=H∩Gamma, the factorization SL₂(Q)=H Gamma identifies H\SL₂(Q) with Lambda\Gamma. This gives the sheet set for an arithmetic cover, not an identity of finite-volume arithmetic and infinite-volume thin quotients.

For a clean measure argument let G be any second countable unimodular locally compact group, Gamma a lattice, and Lambda≤Gamma infinite index. Use left homogeneous spaces Y=Lambda\G, Z=Gamma\G, with Haar quotient measures normalized compatibly. The map p:Y→Z has countably infinite fibers. Choose a measurable fundamental domain for Gamma and enumerate cosets Lambda\Gamma; this identifies measures with product of the base measure and counting measure. It follows:

1. Pullback of any nonzero L² function on Z is never in L²(Y).
2. Periodization P, summing over sheets, is meaningful on functions supported on finitely many sheets, but as a map between these L² spaces it is **not even closable**. Choose fixed nonzero phi in L²(Z). Define f_N at the first N sheets over z to be phi(z)/N and zero elsewhere. Then P f_N=phi whereas ||f_N||₂²=||phi||₂²/N→0.
3. Any invariant Radon measure on Y is proportional to Haar quotient measure (uniqueness of transitive homogeneous invariant measure). Its total volume is infinite. Thus no invariant probability measure on Y can replace the finite-volume automorphic measure.
4. A hypothetical Arthur bound on Z does not imply a bound on L²(Y) merely from the intertwining of formal pullback/periodization formulas, since neither provides the requisite bounded embedding or weak-containment theorem.

These facts apply equally after quotienting by suitable compact opens or compact factors, away from finite stabilizer ambiguities. The mixed group G can be the relevant finite product of archimedean and p-adic factors where Lambda is discrete and actually acts as a cover of an arithmetic quotient.

## What a base gap DOES give: marginal equidistribution, not lift tightness

In the homogeneous-space setting above define the nonnegative fiber norm

    u_f(z) = (sum_{y in p^{-1}(z)} |f(y)|²)^{1/2}.

Then ||u_f||₂=||f||₂. For every right translation g, bijection of the two fibers and the reverse triangle inequality in l² yield

    ||R(g)u_f-u_f||₂ ≤ ||R(g)f-f||₂.

This is an exact, unconditional norm inequality. Suppose a finite measure on G defining a Dirichlet form E has a base Poincare bound E_Z(u)≥c||u-mean(u)||₂² on L²(Z), c>0. (For example use an actual spectral-gap averaging operator; do not assume a particular conjectural cuspidal estimate covers all of this spectrum without checking the continuous and residual parts.) If unit vectors f_n in L²(Y) satisfy E_Y(f_n)→0, then E_Z(u_n)→0, so u_n converges in L² to vol(Z)^(-1/2), by its nonnegativity and norm 1. Consequently u_n² converges in L¹ to vol(Z)^(-1): the pushforwards of |f_n|² are asymptotically equidistributed probability measures on the base.

If further the averaging support generates G and asymptotic invariance holds for all compactly supported averages (e.g. unit almost-invariant vectors for the full action), the mass can still escape every compact region of Y. To see this without incorrectly relying on weak convergence of f_n alone, apply the same asymptotic invariance inequality to v_n=|f_n|, then average with fixed nonnegative compactly supported continuous approximate identity k. The smoothed functions R(k)v_n have norm difference ||R(k)v_n-v_n||₂→0. Local uniform compactness of the smoothed unit ball on homogeneous Y follows by lifting locally to G, Cauchy–Schwarz over a uniformly compact set and translation continuity of k in L². Every weak limit of v_n is invariant; an invariant L² function on infinite-volume transitive Y is zero. Hence R(k)v_n→0 uniformly on compacta (or in local L²), and so v_n→0 in local L². This implies no locally tight subsequence of the lifted probabilities.

Thus a conjectural improved Selberg gap gives a stronger rate of equidistribution on the finite-volume base but never supplies a positive mass return on any fixed compact lift. Such a return or a weak-containment/finite-volume bridge must be obtained independently. This is exactly the type of missing ingredient in the Springer residual thin-cover situation: full complementary density gives all base cosets, yet does not control their representatives' inside-place escape.

No proof that Lambda has finite index or contains a unipotent follows from these formal statements. No such stronger theorem was found in the audited source.
