# Support packing and infinite crossed-nonsplit trace family

Companion to 181b5c8: exact integral-commutator valuation obstruction. No contradiction for actual perfect Springer H.

## 1. Support-transversal reduction

For infinite-order h let S(h) be finite set of nonintegral trace primes. In finite integral-section branch every S(h) nonempty. If there is any finite prime set T meeting all S(h), then H is discrete in the finite diagonal product over T. Indeed H∩∏_{p∈T}SL₂(Z_p) is torsion-only, since infinite-order integral matrices at T would have S(h)∩T empty. Rational torsion subgroup finite (rational finite-order traces give uniformly bounded order; apply bounded-exponent linear Burnside theorem). The intersection of H with this open compact is finite; shrink an identity neighborhood to exclude its other elements. Thus finite-product discreteness, with individual nondiscreteness from no finite quotients, lands in the conditional Greenberg–Shalom obstruction branch. This holds in particular if support sets pairwise intersect, taking T one chosen support. More generally if there is a finite maximal pairwise disjoint family, union is transversal. Contrapositively if H is nondiscrete in every finite product of finite places, one can inductively choose infinitely many infinite-order elements with pairwise disjoint noncompact trace supports.

This packing need not give a cross-split pair. The following exact boundary family shows all-crossed-nonsplit compatible with disjoint supports even for countably generated rational NIU free group.

## 2. Inductive family

Construct rational real hyperbolic matrices a_j with trace x_j=A_j/p_j^{k_j}, p_j≥5 distinct prime, k_j≥2, numerator prime to p_j. Their eigenfields K_j=Q(sqrt(x_j²−4)) are quadratic and squareclasses independent. For i<j arrange:

* K_i nonsplit unramified at p_j, K_j nonsplit unramified at p_i.
* At p_i, v(Δ_(a_j^n))≤2+2v(n) for all n≠0.
* At p_j, v(Δ_(a_i^m))≤ C_ij+2v(m), with finite C_ij chosen before k_j, and 2k_j−1>C_ij.

Construction. Given earlier independent fields, choose fresh p_j≥5 inert in all of them by Chebotarev on their multiquadratic compositum (all-minus Frobenius exists by independence). Avoid previous finite bad primes. In the unramified quadratic extension at p_j, eigenvalue λ_i is a unit, conjugate λ_i^-1. Let r_i be residue order of λ_i², prime to p_j. It is finite, and λ_i not a root of unity because a_i hyperbolic at its own support p_i. Then C_ij=v_pj(Δ_(a_i^r_i)) finite; if r_i divides m, LTE gives v Δ_(a_i^m)=C_ij+2v(m), otherwise valuation0. Choose k_j sufficiently large.

At every earlier p_i choose residue x with x²−4 nonsquare: take a noncentral norm-one eigenvalue in F_(p_i²), x its trace. Let r be residue order of its square. The Chebyshev factor
    Δ_(M^r)=(x²−4)·U_(r−1)(x/2)^2,  x=tr M,
has U-factor a simple root mod p_i at this residue: express it as (λ^r−λ^-r)/(λ−λ^-1); numerator derivative nonzero (r prime to p_i, λ^r=±1), denominator nonzero and dx/dλ nonzero. Thus among lifts of x mod p_i² exactly one makes U divisible by p_i². Choose any other, giving v Δ_(M^r)=2. LTE then yields the second condition for the rational lift, regardless further digits.

Choose a new odd prime r_j not equal to p_j or earlier primes and unramified in all previous K_i. Impose trace x_j≡2+r_j mod r_j², making Δ_j valuation1 at r_j. This ensures new squareclass independent of earlier ones (largest-index argument). All these trace congruences are realized by numerator A_j via CRT since denominator p_j^{k_j} a unit at each imposed place; also impose numerator nonzero mod p_j. Choose A_j arbitrarily large, giving x_j>2. Rational companion matrix realizes the trace, semisimple real hyperbolic.

## 3. All cross pair power commutators nonintegral

For i<j, if tr([a_i^m,g a_j^n g⁻¹]) globally integral, g arbitrary rational, crossed nonsplit commutator lemma at p_i forces
    2 k_i |m| ≤ 2+2v_pi(n) ≤ 2|n|,
hence 2|m|≤|n|. At p_j it forces
    2 k_j |n| ≤ C_ij+2v_pj(m) ≤ C_ij+2|m|−2 ≤ C_ij+|n|−2,
impossible by 2k_j−1>C_ij. Thus no nonzero pair of powers with any rational conjugator has globally integral commutator trace.

One may arrange exact countably free NIU group without changing this obstruction. Choose countably many pairwise disjoint open attracting/repelling interval pairs in RP¹, rational conjugate each a_j to move its two real endpoints into its designated intervals (PGL₂(Q) or SL₂(Q) dense real projective orientation-preserving maps; endpoint action flexible), then replace by sufficiently large positive powers for strict Schottky ping-pong and uniform expansion, as in prior reserve construction. The group on these generators is free, all nonidentity cyclically reduced words hyperbolic, so NIU. Individual generator support remains singleton {p_j}; eigenfields unchanged under powers. Every pairwise power-commutator obstruction survived, since already for arbitrary original powers and ambient rational conjugation.

This model does not prove that every nonidentity word has nonintegral trace; it specifically refutes a support-packing or Ramsey argument that infinitely many disjoint supports force a cross-split pair or integral commutator of powers. It also lacks perfectness and representation uniqueness. Actual H could have further arithmetic constraints on its eigenfields that rule out this pattern; none obtained.
