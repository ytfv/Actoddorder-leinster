# Cross-prime marked witness constraints

**Status:** Exact necessary constraints and conditional incompatibilities; no unconditional general proof.

A multiplicity-only residue sieve cannot exclude the nearly-squarefree profile \((2,1^{n-2})\) unless a good prime for degree n itself is found: every nonmonomial modular CA model must have at least one repeated root and can absorb this profile into its residue partition. Preserve original witness labels instead.

Center original polynomial at label C=0 and distinguish actual repeated first-derivative witness R. Choose a marked original witness \(\omega_k\) for every normalized derivative of degree k, choosing C canonically whenever its exact coefficient is zero. For every prime, enumerate residue partitions of labeled roots and impose the marked normalized Hasse equations at the corresponding residue variables together with exact coefficient-zero constraints shared across all primes. Distinct original labels may merge; labels known identical must always merge. The intersection of feasible witness patterns across primes is a stronger CSP than unmarked partition feasibility.

## Example cross-prime incompatibility
If \(n=mp+1,\ p>m\) and centered p-reduction is \(X(X^{mp}+c)\), \(c\ne0\), then the centroid is a singleton. For \(1\le j<m\) the top normalized derivatives of degrees \(jp,jp+1\) have only the centroid residue root, so the actual centered coefficients \(a_{jp}=a_{jp+1}=0\) exactly. Suppose \(q=jp+1\) is another prime with \(q>n/2\), and \(u=n-q=(m-j)p\). Then in particular \(a_q=a_u=0\). In a full q-block reduction \(F=(X-\alpha)^q A\), degree A=u, if \(\alpha\notin\mathrm{roots}(A)\), the coefficient at top index q is \(-\alpha^q\), so \(a_q=0\) forces \(\alpha=0\). But top index u has coefficient \(A(0)\ne0\), contrary to exact \(a_u=0\). Thus two such reduction branches cannot coexist. If degree-u CA is valid in characteristic q, the disjointness premise follows from the earlier near-prime argument. The same principle extends when \(XQ(X^p)\) has a centered squarefree residual Q: its first derivative and top linear derivative witnesses must correspond to actual singleton centroid, producing exact zero coefficients at indices \(p,p+1,(m-1)p,(m-1)p+1\). All-small reductions at q may still evade the incompatibility.

For n=2p+1, the symmetric branch \(X(X^{2p}+c)\) forces both exact coefficients a_p,a_{p+1} to vanish; the asymmetric branch \(X(X^p+a/2)^2\) forces a noncentroid witness for top derivative degree p, hence a_p nonzero. This is witness identity information not present in mere multiplicity profiles.

No universal conflicting prime pair has been proved; large root count can evade full-block hypotheses. Use only as exact branch pruning, not as a completed solution.
