# Ramification-independent p-adic clustering of CA roots

**Status:** New proof candidate independently reviewed by coordinator; further hostile audit pending. Root separation/height restriction, not an unrestricted solution.

Take a hypothetical characteristic-zero Casas–Alvero polynomial of degree \(n\), algebraize preserving all root/witness incidences, embed in a p-adic algebraic closure, and normalize all roots integral with maximal root radius 1. For any root \(\alpha\) (integral), translate to \(\alpha=0\). The translated coefficients have the form
\[
F(X+\alpha)=\sum_{j=0}^n \binom nj a_{n-j}X^j
\]
with each \(a_i\) integral: \(a_0=1\), and normalized Hasse evaluation at the chosen integral witness for degree \(i\) gives \(a_i=-\sum_{k<i}\binom ik a_k w_i^{i-k}\); for \(i=n\) it is zero since \(\alpha\) is a root. Therefore for the coefficient \(c_j\) of \(X^j\) its valuation is at least \(v_p\binom nj\). Write \(p^a\parallel n\). For \(0<j<n\),
\[
v_p\binom nj\ge a-v_p(j)
\]
by \(\binom nj=(n/j)\binom{n-1}{j-1}\).

Fix \(1\le b\le a\) and let \(t>0\) be a rational valuation radius such that
\[
t<\lambda_b:=\min_{1\le j<n,\ p^b\nmid j}\frac{a-v_p(j)}{n-j}.
\]
If the index set is empty there is no restriction. In the scaled polynomial \(F(\alpha+\pi X)\), \(v(\pi)=t\), the coefficient at index \(j\) not divisible by \(p^b\) has valuation \(v(c_j)+jt>nt\), while the monic highest coefficient has valuation \(nt\). Thus no forbidden index attains the minimum coefficient valuation. Normalize the scaled polynomial by a scalar of its minimum valuation. Its nonzero residue polynomial's degree, which counts exactly the original roots in the closed disk \(v(z-\alpha)\ge t\) including multiplicities, must be divisible by \(p^b\). This disk-count identity follows from multiplicativity of the Gauss norm and reduction of the individual linear factors: roots in the disk contribute linear factors and those outside contribute nonzero constants.

Consequently, for every \(t<\lambda_b\) the ultrametric partition into depth-\(t\) clusters consists entirely of blocks whose total degree-weight is divisible by \(p^b\). Finitely many root distances permit passage to the exact closed threshold \(t=\lambda_b\). In particular \(\lambda_b\ge(a-b+1)/n\); thus \(p^a\)-divisible clusters appear at depth at least \(1/n\), and \(p\)-divisible clusters at depth at least \(a/n\), with nested partitions. For \(b=a\), the coarse threshold improves to at least \(1/(n-p^{a-1})\): indices with \(v_p(j)=a-1\) have \(j\ge p^{a-1}\), while indices with smaller valuation have numerator at least 2 and hence ratio at least \(2/(n-1)\ge 1/(n-p^{a-1})\) (since \(p^a\le n\)).

The bound depends only on \(n,p\), not the ramification degree of the splitting field, and strengthens ordinary residue multiplicity partition restrictions. A possible use is a discriminant/projective-height inequality across primes; no archimedean upper bound sufficient for contradiction has yet been proved.


## Product-formula consequence and exact remaining obstruction

Let distinct root labels \(\alpha_i\) have weights \(m_i\), and fix a number field containing all roots. For each place \(v\), \(D_v=\max_{i,j}|\alpha_i-\alpha_j|_v>0\). The homogeneous diameter height is \(H=\sum_v w_v\log D_v\), with standard local weights summing to one over places over each rational prime. This quantity is invariant under a common affine scaling by the product formula. For every distinct pair,
\[
H=\sum_vw_v\log(D_v/|\alpha_i-\alpha_j|_v),
\]
where all summands are nonnegative. Put \(W=\sum_{i<j}m_i m_j>0\).
At each prime \(p\mid n\), \(q=p^{v_p(n)}\), the normalized cluster blocks have weights \(w_B\) positive multiples of \(q\). Thus the weighted distinct-pair count within blocks is
\[
\sum_B\binom{w_B}{2}-\sum_i\binom{m_i}{2}\ge n(q-1)/2-\sum_i\binom{m_i}{2}.
\]
Each such pair has normalized difference valuation at least \(1/(n-p^{a-1})\). Averaging the product-formula identity yields
\[
H\ \ge\ \frac1W\sum_{p\mid n}
\frac{\log p}{n-p^{v_p(n)-1}}
\max\left(0,\frac{n(p^{v_p(n)}-1)}2-\sum_i\binom{m_i}2\right).
\]
The nested depths give additional nonnegative increments by layering the pair count at each threshold.

This is not yet a contradiction: no upper bound on \(H\) sufficiently small follows from the archimedean normalized Hasse recurrence. Choosing one root pair of distance one at one place does not ensure the same pair realizes the diameter at every place. The missing proof must control this global affine height or impose extra lift-level root identities.

Furthermore, the profile \((2,1^{n-2})\) is compatible with the partition of any nonmonomial characteristic-p Hasse-CA reduction: the first derivative condition ensures a repeated root, so assign the original double label to a residue block of weight at least two and distribute all simple labels to fill the remaining weights. Consequently no argument relying solely on separate residue-profile feasibility at each prime can eliminate that profile unless it proves that some prime is good for degree \(n\) itself. A general proof must exploit actual lift-level equations or genuinely coupled cross-prime/archimedean constraints.



For clarity, using the coarse exact thresholds \(t_b=(a-b+1)/n\), \(t_{a+1}=0\), let \(C_b=\max(0,(np^b-\sum_i m_i^2)/2)\). Layering the weighted pair count gives
\[
HW\ge \sum_{p\mid n}\frac{\log p}{n}\sum_{b=1}^{v_p(n)} C_b.
\]
One may replace the coarse thresholds by \(\lambda_b\) using their successive differences to improve the lower bound. When \(n\) itself is a prime power, the unique possible weight-\(n\) cluster at positive depth contradicts normalized diameter one, recovering the classical prime-power theorem directly.

## General digitwise cluster-mass restriction at positive depth
For any prime p (including p∤n), define J={j:0<j<n, binom(n,j)≡0 mod p}, and L=min_{j∈J} v_p(binom(n,j))/(n−j), with L=∞ if J empty. Normalize all roots to integral differences and diameter one. For every 0≤t<L, center at any actual root α and scale by π with valuation t (rational t suffices). Each forbidden index j has coefficient valuation at least v_p(binom(n,j))+jt>nt, so cannot survive Gauss normalization since leading monic term has valuation nt. Hence degree m of the scaled residue is an index with binom(n,m) a unit, i.e. m is digitwise ≤n in base p (Lucas). That degree equals the multiplicity mass of the closed disk of depth t by individual-factor Gauss norm. The closed threshold t=L follows by choosing t below L but above all finitely many root distances less than L. Thus **every depth-L cluster mass is a base-p submask of n**, not only divisible by the full p-part of n. For n=p+u (0<u<p), all clusters have mass ≤u or ≥p; forbidden indices u+1,...,p−1 have valuation1, so for u≤p−2, L=1/(p−1) exactly. In particular n=p+1 and any hypothetical repeated root force a mass-p cluster at depth at least 1/(p−1), not just mod p. More generally if M>u, the mass≥p cluster persists to this depth. This is an exact strengthening of residue-only dichotomies, but does not by itself contradict any characteristic-zero lift.
