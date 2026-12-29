# Marked mod-4 and mod-8 higher-lift restrictions for n=3·2^a

**Status:** General exact necessary conditions; algebra checked by coordinator, hostile audit requested. These are genuine higher-lift constraints, not sufficient to prove the conjecture.

Let \(q=2^a,\ n=3q\), \(a\ge2,\ h=q/2,\ g=q/4\). For a hypothetical characteristic-zero CA polynomial use binomial-normalized coefficients \(a_i\), top derivative polynomials \(B_k(X)=\sum_{i\le k}\binom ki a_iX^{k-i}\), witnesses \(w_k\), and p-adic normalize at 2. The actual witnesses \(w_q,w_{2q}\) lie in opposite residue clusters by contracted degree-three CA. Affine-normalize **these** marked roots to \(w_q=0,w_{2q}=1\); no assumption of centroid origin is needed. Then \(a_q=0,a_n=0\), reduction \(F=X^{3q}+X^q\), centroid residue class at 1, simple contracted root class at 0 of weight q.

## Mod4

Recurrence at k=2q gives \(a_{2q}\equiv-1\pmod4\) since binomial coefficients at internal i except q have valuation≥2. In \(F(1)=0\), only indices \(0,h,q,2q,5h,3q\) have coefficients nonzero mod4; binom(3q,2q)≡3, binom(3q,h)≡binom(3q,5h)≡2. Hence
\[
a_h+a_{5h}\equiv1\pmod2
\]
as a valuation inequality, including ramified fields. Let \(x,y\in\{0,1\}\) be residue classes of \(w_h,w_{5h}\). Lucas gives \(\bar a_h=x,\ \bar a_{5h}=xy\), thus \(x(1+y)=1\), forcing x=1,y=0. These fixed marked labels realize opposite residue classes in every place above2.

Local sharpened cluster depth in simple class gives \(v(w_{5h})\ge1/h\). Recurrence at k=5h yields \(v(a_{5h})\ge1\): i≤4h exponent≥h, others have even binomial coefficient. Hence \(v(a_h-1)\ge1\). Since a_h≡−w_h^h mod2 and all internal binom(h,i) even, \(v(w_h^h-1)\ge1\), giving \(v(w_h-1)\ge1/h\) (if smaller, ε^h in (1+ε)^h−1 is uniquely least). Both newly marked roots now at least depth 1/h relative to their respective fixed endpoints.

## Mod8 and renormalization
One may choose any 0,1 endpoints within the two marked pairs {w_q,w_{5h}}, {w_{2q},w_h}. The four marked deviations remain at depth≥1/h and all residue witness assignments remain unchanged. Work with normalized coefficients in each such normalization and abbreviate
\[
A=a_h,\ B=a_{5h},\ C=a_{3h},\ Q=a_q,\ D=a_{2q},\quad
E=\overline{(w_h-1)^h/2},\quad Y=\overline{w_{5h}^h/2},\quad Z=\overline{w_q^h/2}.
\]
Recurrences give \(v(Q)\ge2,\,\overline{Q/4}=Z²+Z\), from indices 0,h. Also \(D\equiv-1-4(A+C)\pmod8\) since \(w_{2q}^{4h}\equiv1\pmod8\), i=q term valuation≥3, i=h,3h coefficients4. At fractional precision \(>1\),
\(A\equiv-1-(w_h-1)^h-2a_g\) and \(B\equiv w_{5h}^h\), using the unique internal binomial valuation-one term g in h and the leading valuation in 5h recurrence.

The binomial table \(\binom{3q}{jg}\bmod8,j=0,\dots,12\) equals [1,4,2,4,7,0,4,0,7,4,2,4,1]; every other index coefficient vanishes mod8. This table follows by repeated doubling starting n=12: \(\binom{2N}{2k}/\binom Nk\) is the product of odd numerator/denominator ratios \(1+2(N-k)/(2j-1)\). For N divisible4 and even k, the product is1 mod8 (factors all1 or 5 with even number); for odd k the original binomial has valuation≥2, so the odd product preserves it mod8. Division here is in the 2-adic rational field.

Insert the estimates in F(1)=0 mod8, divide by4 and reduce. Exact resulting residue relation:
\[
E+Y+Z²+Z=1+\bar a_{3g}+\bar a_{9g}+\bar a_{11g}=R_0.
\]
The right side invariant under all four marked normalizations by the recurrence on residues. In original w_q=0,w2q=1, R0=E+Y. Normalize w_q=0,w_h=1: R0=Y (scale residue1), hence E=0. Normalize w5h=0,w_h=1: R0=Y²+Y since Z now is Y. Thus Y²=0, so Y=0. Therefore
\[
\boxed{v(w_h-w_{2q})>2/q,\qquad v(w_{5h}-w_q)>2/q}
\]
in the unit-diameter normalization, strengthening the previous inequalities strictly, with a further exact binary relation \(R_0=0\).

**Open next step:** bootstrap with higher powers of 2 and altered affine normalizations, to force exact coincidences or incompatible new marked witness assignments. Merely strict finite depths do not imply equality. The marked pair and cluster masses alone have a known maximal-support model that fails other derivative conditions (see cross_prime_marked_witness_sieve.md), so retain the full simultaneous derivative system.


## Further local consequences and recursion obstacle (05:15)

In original w_q=0,w_{2q}=1 normalization, compare F(1)=0 after using any mass-2q root as endpoint1. Marked w_h,w_{2q} differ by depth>1/h, and both mass-q marked witnesses depth≥1/h. Mod4 yields \(1-3S^4-2S=0\bmod4\) where \(S=w_{2q}^h\) in the new chart; \(s=S-1\) satisfies \(s^4+2s²+2s=0\bmod4\). Hence \(v(s)=1/3\) or ≥1. Thus every root in mass-2q class has distance to w_{2q} of exact depth1/(3h) or at least1/h; outer directions satisfy \((w-1)^{3h}/2=1\) in residue. More precisely at original center1, coefficient of X^h in F(1+X) has valuation1 (B_{5h}(1) residue1 by Lucas), coefficient X^{2h}=0 exactly, coefficient X^{4h} unit, all other positive j<4h coeff valuation≥2. Newton first face endpoints h,4h slope1/(3h); three cube directions each mass h, central h. Comparing lower coefficients to the h coefficient gives central depth≥2/h. Therefore w_h is central and \(v(w_h-w_{2q})\ge2/h\).

Mass-q at0: a_{5h} val≥1 gives coefficient X^h val≥2; other j<2h coeffs v≥a−v₂(j). Compare with X^{2h} unit to improve depth uniformly to ≥4/(3h). Next g=h/2 markers: mod8 binary relation forces w_g,w_{11g} opposite classes; using fractional recurrences in O/2, arithmetic agent reports whichever is in mass2q lies central h. If w_g mass-q, coefficient X^g val2 gives exact first face in mass-q with three outer directions each weight g and central g, w_g and w5h forced central depth≥2/g; if w_g mass2q, coeff X^g val>3 and mass-q improves depth≥12/(7h). Detailed derivations require further independent audit beyond established mod8. Mod16 scaling comparison gives E²+zE=0 with z residue of w_g and E=ε^g/2 residue for ε=w_h−1; z0 forces deeper, z1 may allow a new outer direction.

Key obstruction: the cluster that shrinks to mass d at marked index d contains w_d, **not** the derivative-order-d witness w_{n−d}. Thus even a perfect dyadic marker opposition recursion could isolate the centroid rather than the first derivative witness. Need further witness allocation constraints. Moreover a binary word in n=24ℓ (ℓ a power of2) T={3ℓ,4ℓ,7ℓ,16ℓ,22ℓ} respects earlier z0 marker restrictions, has β_n(T) divisible16, but next markers both zero. Stabilization of binomial residues by odd-factor product mod16 makes this exact at all ℓ. No direct marker induction follows from β divisibility. See witness_multinomial_perturbation.md for exact influence/suffix identity and further scope.

An auxiliary local derivative lemma: if integral factors Q,R of the separated mass-q,2q clusters have unit resultant, F'=n g integral implies Q',R' coefficientwise divisible by 2^a by reducing mod2^a and inverting the opposite factor modulo Q or R. Thus local Taylor coefficients have v≥a−v₂(j). At shared Hasse-order j witness α inside Q (j<q), product rule gives \(Q^{[j]}(\alpha)R(\alpha)\) canceled by mixed terms of valuations ≥\(2a-v₂(\ell)-v₂(j-\ell)\), exceeding baseline by at least1; for j=2^b excess≥a−b+2. This may retain normalized local derivative incidence, but does not ensure every order's witness lies in a given cluster. No family resolution yet.

Degree24 illustrative z0 branch: take common scale π¹²=2. Mass16 outer directions at depth1/12, mass8 outer at depth1/3=π⁴, central4 possible next face at depth2/3=π⁸ each have cube-root phase labels in F4 under the stated leading coefficient premises. Binary T={3,4,7,16,22} survives mod16 with w1,w23 in mass-q; its first outer corrections occur at valuation3+1/12 and subsequent mixed scales, so a full fractional leading-phase system is needed. Specialist asked computation track to inspect. No degree24 contradiction proved.

**Audit correction (05:22):** The earlier binary word T={3ℓ,4ℓ,7ℓ,16ℓ,22ℓ} was mis-evaluated; at ℓ=1 its f_binary(1)=−16028597580424≡8 mod16, not0, and weighted expansion excludes it under the specified cluster bounds. A corrected simpler candidate T={4ℓ,16ℓ,22ℓ} satisfies the same old marker bits and passes the exact mod16 recurrence at ℓ=1; specialist checking all scales. Do not use the prior word as a mod16-surviving obstruction. Neither word is an actual CA counterexample.
