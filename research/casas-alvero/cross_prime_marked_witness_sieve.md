# Cross-prime marked witness constraints

**Status:** Exact necessary constraints and conditional incompatibilities; no unconditional general proof.

A multiplicity-only residue sieve cannot exclude the nearly-squarefree profile \((2,1^{n-2})\) unless a good prime for degree n itself is found: every nonmonomial modular CA model must have at least one repeated root and can absorb this profile into its residue partition. Preserve original witness labels instead.

Center original polynomial at label C=0 and distinguish actual repeated first-derivative witness R. Choose a marked original witness \(\omega_k\) for every normalized derivative of degree k, choosing C canonically whenever its exact coefficient is zero. For every prime, enumerate residue partitions of labeled roots and impose the marked normalized Hasse equations at the corresponding residue variables together with exact coefficient-zero constraints shared across all primes. Distinct original labels may merge; labels known identical must always merge. The intersection of feasible witness patterns across primes is a stronger CSP than unmarked partition feasibility.

## Example cross-prime incompatibility
If \(n=mp+1,\ p>m\) and centered p-reduction is \(X(X^{mp}+c)\), \(c\ne0\), then the centroid is a singleton. For \(1\le j<m\) the top normalized derivatives of degrees \(jp,jp+1\) have only the centroid residue root, so the actual centered coefficients \(a_{jp}=a_{jp+1}=0\) exactly. Suppose \(q=jp+1\) is another prime with \(q>n/2\), and \(u=n-q=(m-j)p\). Then in particular \(a_q=a_u=0\). In a full q-block reduction \(F=(X-\alpha)^q A\), degree A=u, if \(\alpha\notin\mathrm{roots}(A)\), the coefficient at top index q is \(-\alpha^q\), so \(a_q=0\) forces \(\alpha=0\). But top index u has coefficient \(A(0)\ne0\), contrary to exact \(a_u=0\). Thus two such reduction branches cannot coexist. If degree-u CA is valid in characteristic q, the disjointness premise follows from the earlier near-prime argument. The same principle extends when \(XQ(X^p)\) has a centered squarefree residual Q: its first derivative and top linear derivative witnesses must correspond to actual singleton centroid, producing exact zero coefficients at indices \(p,p+1,(m-1)p,(m-1)p+1\). All-small reductions at q may still evade the incompatibility.

For n=2p+1, the symmetric branch \(X(X^{2p}+c)\) forces both exact coefficients a_p,a_{p+1} to vanish; the asymmetric branch \(X(X^p+a/2)^2\) forces a noncentroid witness for top derivative degree p, hence a_p nonzero. This is witness identity information not present in mere multiplicity profiles.

No universal conflicting prime pair has been proved; large root count can evade full-block hypotheses. Use only as exact branch pruning, not as a completed solution.


## Fixed witness diameter and a hostile maximal-support model

For any finite place, the full root diameter equals the diameter of any selected complete witness set. Translate by a witness and let \(\delta\) be minimum valuation of the others. The normalized triangular recurrence gives \(v(b_k)\ge k\delta\) (including constant coefficient since zero root); any original root of valuation <δ would make its leading monomial uniquely least in F(root), impossible. Reverse inequality since witnesses are roots. Thus normalized residue blocks must contain at least two actual selected witness classes. At archimedean places no equality follows; projective heights can differ.

For \(n=3q, q=2^e\), the same marked witnesses at top degrees q and 2q have different residue roots at every place above2, by the two nonmonomial characteristic-two cubic orientations and unique normalized root equations. They realize full diameter locally. However this pair and all nested cluster mass bounds are not enough, even for nearly squarefree profiles. For \(q\ge4\),
\[
F_t=X^q(X-1)^{2q-1}(X+1)+tX^2(X-1)
\]
has exact roots 0,1 and exact common-root conditions for Hasse orders q and 2q: the low-degree perturbation does not affect these derivatives; the base cancellation in the order-2q coefficient at 0 uses \(\binom{2q-1}{q}=\binom{2q-1}{q-1}\), while the root1 has high multiplicity in the base. At any sufficiently small nonzero 2-adic t, the roots retain all finite disk-count constraints of the base polynomial by Gauss-norm perturbation at the established finitely many thresholds. For generic such t, the bracket in
\(F_t=X²(X-1)[X^{q-2}(X-1)^{2q-2}(X+1)+t]\)
is squarefree and avoids0,1 (only finitely many critical values excluded), giving profile (2,1^(3q−2)). This is not a CA polynomial in general; it disproves any attempt to infer impossibility from the two marked Hasse equalities and cluster masses alone. Use additional simultaneous derivatives.

For n with exactly two prime factors p and q, the top-index sets used by the two contractions have no common proper positive index (their least common multiple is n). Directly contradicting identical contracted indices across these two primes is impossible without incorporating nonmultiple-order constraints.

