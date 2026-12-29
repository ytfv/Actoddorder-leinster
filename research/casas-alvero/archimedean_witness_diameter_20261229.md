# Archimedean witness-diameter bound (29 December 2026)

**Status:** Unconditional all-degree estimate for an arbitrary complex Casas–Alvero polynomial. It is a new comparison lemma for the global-height route, not a solution of the unrestricted conjecture. The accompanying exact-arithmetic audit checks the coefficient majorant in degrees through 120; the mathematical proof below is analytic and does not depend on that finite check.

## 1. Statement

Let \(f\in\mathbb C[X]\) be monic and nontrivial Casas–Alvero of degree \(n\ge2\). Choose one root \(\alpha\) of \(f\), and, for each \(1\le k<n\), choose a root \(\beta_k\) common to \(f\) and its \(k\)-th derivative. (The chosen witnesses need not be distinct.) Put
\[
\mathcal W=\{\alpha,\beta_1,\ldots,\beta_{n-1}\},\qquad
D=\operatorname{diam}(\mathcal W)
 =\max_{u,v\in\mathcal W}|u-v|.
\]
Then \(D>0\), and every root \(\gamma\) of \(f\) satisfies
\[
\boxed{|\gamma-\alpha|\le 3nD.}
\]
In particular,
\[
\boxed{\operatorname{diam}(\operatorname{Roots}(f))\le6nD.}\tag{1}
\]

The estimate is independent of the number of distinct roots, their multiplicities, and the chosen witness assignment.

## 2. Proof

Translate by \(\alpha\) and write
\[
P(Z)=f(\alpha+Z)=Z^n+\sum_{j=1}^{n-1}c_jZ^j.
\]
For each \(k\), let \(d_k=\beta_k-\alpha\). Since \(\beta_k\) is a root of the \(k\)-th derivative, the \(k\)-th Hasse derivative vanishes at \(d_k\):
\[
0=P^{[k]}(d_k)=\sum_{j=k}^n\binom jk c_jd_k^{j-k}.
\]
Here Hasse and ordinary derivative vanishing are equivalent in characteristic zero. Isolating the \(j=k\) term gives the triangular recurrence
\[
c_k=-\sum_{j=k+1}^n\binom jk c_jd_k^{j-k},
\qquad 1\le k<n. \tag{2}
\]
By definition of \(\mathcal W\), \(|d_k|\le D\).

First \(D\ne0\): if \(D=0\), all \(d_k=0\), and descending induction in (2) gives \(c_{n-1}=\cdots=c_1=0\). Then \(f=(X-\alpha)^n\), contrary to nontriviality.

Set \(A=3nD/2\). We prove by descending induction that
\[
|c_k|\le A^{n-k}\qquad(1\le k\le n),
\]
where \(c_n=1\) is the base case. Suppose the estimate is known for \(j>k\), and put \(m=n-k\). From (2),
\[
\begin{aligned}
|c_k|
&\le\sum_{s=1}^{m}\binom{k+s}{k}|c_{k+s}|D^s\\
&\le A^m\sum_{s=1}^{m}\binom{k+s}{s}\left(\frac{D}{A}\right)^s\\
&\le A^m\sum_{s=1}^{m}\frac{(2/3)^s}{s!}
 < A^m. \tag{3}
\end{aligned}
\]
For the third line, \(k+s\le n\) gives
\(\binom{k+s}{s}\le n^s/s!\), and \(D/A=2/(3n)\).
For completeness, the strict numerical inequality is elementary:
\[
\sum_{s=1}^{\infty}\frac{(2/3)^s}{s!}
<
\frac23+\frac29+\sum_{s=3}^{\infty}2\left(\frac13\right)^s
=\frac23+\frac29+\frac19=1.
\]
Indeed \(s!\ge2^{s-1}\) for \(s\ge3\), with strict inequality, and the tail is bounded by the displayed geometric series. This proves (3) for every \(k\).

Now let \(z=\gamma-\alpha\) for any root \(\gamma\). If \(|z|>2A=3nD\), then \(q=A/|z|<1/2\). The root equation and (3) imply
\[
1
=\left|\sum_{k=1}^{n-1}\frac{c_k}{z^{n-k}}\right|
\le\sum_{m=1}^{n-1}q^m
<\frac{q}{1-q}<1,
\]
a contradiction. Therefore every root lies in the closed disk of radius \(3nD\) about \(\alpha\), proving (1).

No root-count, multiplicity, geometric-convexity, or p-adic hypothesis is used.

## 3. Global-height consequence

Assume the roots of \(f\) and the selected witnesses are algebraic, and let \(K\) be a number field containing them. Write
\[
\Delta_v=\operatorname{diam}_v(\operatorname{Roots}(f)),\qquad
D_v=\operatorname{diam}_v(\mathcal W)
\]
at each place \(v\) of \(K\), with the usual normalized local weights
\(w_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]\).

At an archimedean place, (1) gives
\[
1\le\frac{\Delta_v}{D_v}\le6n.
\]
At a non-archimedean place, the already formalized all-anchor witness-radius recurrence in AllAnchorWitnessDiameter.lean gives the stronger equality
\[
\Delta_v=D_v.
\]
In fact, that recurrence puts every root in the \(D_v\)-ball about the anchor; the ultrametric inequality then puts all pairs of roots at distance at most \(D_v\), while \(\mathcal W\) is itself a subset of the root set.

Consequently, for the corresponding homogeneous diameter heights,
\[
h_{\rm roots}=\sum_vw_v\log\Delta_v,\qquad
h_{\mathcal W}=\sum_vw_v\log D_v,
\]
we obtain the degree-uniform comparison
\[
\boxed{0\le h_{\rm roots}-h_{\mathcal W}\le\log(6n).}\tag{4}
\]
The upper bound uses \(\sum_{v\mid\infty}w_v=1\). The two heights, and their difference, are invariant under a common affine scaling by the product formula.

The algebraicity assumption is no extra restriction when applying this to a hypothetical fixed-degree counterexample: choose a finite root-label witness assignment, encode the common-root equations and the nonvanishing of all root differences as a finite polynomial system over \(\mathbb Q\), and use the weak Nullstellensatz to obtain an algebraic point whenever the system has a complex point.

## 4. Interaction with the p-adic cluster lower bound

The existing padic_cluster_depths.md gives a lower bound \(L(n;m_1,\ldots,m_r)\) for \(h_{\rm roots}\) from the nested prime-power clusters, where \(m_i\) are the distinct-root multiplicities. Combining it with (4) transfers that bound to the same marked witness set:
\[
h_{\mathcal W}\ge L(n;m_1,\ldots,m_r)-\log(6n). \tag{5}
\]
This is a useful strengthening of the old comparison, which had no archimedean control at all: the discrepancy between the full-root and marked-witness diameter heights is now at most logarithmic in the degree, uniformly in the distinct-root count.

## 5. Exact remaining obstacle

Equation (5) is still a lower bound, not a contradiction. The research checkpoint has no upper bound for \(h_{\mathcal W}\) in terms of \(n\) and the multiplicities. The product formula for each individual difference does not give such an upper bound for the height of the maximum over all marked witness differences: the pair attaining the maximum may vary from place to place. The archimedean estimate controls only the ratio of the two local diameters, not the absolute size of either one.

Thus this argument closes one part of the global-height gap but does not close the unrestricted conjecture. The remaining task is to prove a degree-controlled upper bound for the marked witness-diameter height, or to derive a further coupled lift identity that contradicts the p-adic lower bound. Neither is established here.

## 6. Reproducibility and formalization status

Run the following command:

    python3 research/casas-alvero/archimedean_witness_diameter_audit.py

The script uses only Python's standard library and exact integer/rational arithmetic. It checks the induction majorant and the finite normalized sums for all \(2\le n\le120\). This is a consistency audit, not the proof of the all-degree estimate; the all-degree proof is Section 2.

The current execution environment has no lean/lake executable, so I have not added an uncompiled Lean file or claimed a new Lean verification. The non-archimedean input cited above is the existing AllAnchorWitnessDiameter.lean; formalizing the archimedean induction in Lean remains open.
