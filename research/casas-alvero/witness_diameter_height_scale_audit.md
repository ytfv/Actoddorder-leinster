# Scale audit: the current p-adic cluster lower bound is below the archimedean loss

**Purpose:** Quantify exactly why the existing cluster-depth/product-formula estimate and the all-anchor \(2n/\log(3/2)\) archimedean comparison do not yet contradict each other. This is a bound on the displayed necessary-condition expression, not a new restriction on actual CA polynomials.

Let \(m_1,\ldots,m_r\) be the positive root multiplicities of a nontrivial degree-\(n\) polynomial, \(r\ge2\), and put
\[
B=\sum_{i<j}m_im_j=\frac{n^2-\sum_i m_i^2}{2}.
\]
Since the largest possible sum of squares for a nontrivial positive-integer partition of \(n\) is \((n-1)^2+1\),
\[
B\ge n-1.
\tag{1}
\]

For each \(p^a\parallel n\), the coarse layered cluster estimate recorded in `padic_cluster_depths.md` has the form
\[
L_{\rm cl}=
\frac1B\sum_{p^a\parallel n}\frac{\log p}{n}
 \sum_{b=1}^{a} C_{p,b},
\qquad
C_{p,b}=\max\!\left(0,\frac{np^b-\sum_i m_i^2}{2}\right).
\tag{2}
\]
The single-threshold estimate used in `all_anchor_witness_diameter.md` is no larger for the following argument; the same bound applies to it.

Since \(C_{p,b}\le np^b/2\) and \(p^a\le n\),
\[
\begin{aligned}
\frac{\log p}{nB}\sum_{b=1}^{a} C_{p,b}
&\le \frac{\log p}{2B}\sum_{b=1}^{a}p^b\\
&=\frac{\log p}{2B}\frac{p(p^a-1)}{p-1}\\
&\le \frac{n}{2B}\frac{p}{p-1}\log p\\
&\le \frac{n}{2(n-1)}\frac{p}{p-1}\log p,
\end{aligned}
\tag{3}
\]
using (1). Thus
\[
L_{\rm cl}\le
\frac{n}{2(n-1)}
\sum_{p\mid n}\frac{p}{p-1}\log p.
\tag{4}
\]

Splitting off \(p=2\), and using \(p/(p-1)\le3/2\) for every odd prime, gives the explicit bounds
\[
L_{\rm cl}\le
\begin{cases}
\displaystyle
\frac{n}{n-1}\left(\frac34\log n+\frac14\log2\right),
&2\mid n,\\[1.2ex]
\displaystyle
\frac{3n}{4(n-1)}\log n,
&2\nmid n.
\end{cases}
\tag{5}
\]
For even \(n\ge4\), the first line is at most \(\log n+\frac13\log2\). Since \(\frac13\log2<\log4<\log(2/\log(3/2))\), this is strictly below \(\log(2n/\log(3/2))\). For odd \(n\ge5\), the second line is less than \(\log n<\log(2n/\log(3/2))\); the remaining case \(n=3\) is immediate. Consequently
\[
\boxed{L_{\rm cl}<\log(2n/\log(3/2))\qquad(n\ge3).}
\tag{6}
\]

## Interpretation

The all-anchor diameter estimate gives
\[
0\le h_{\rm diam}(\mathrm{Roots}(f))
      -h_{\rm diam}(W_\alpha)\le\log(2n/\log(3/2)),
\]
where \(W_\alpha\) is a selected witness skeleton, and the product formula gives \(h_{\rm diam}(W_\alpha)\ge0\) whenever it contains at least two distinct labels. Combining this with the current coarse layered cluster lower bound \(h_{\rm diam}(\mathrm{Roots}(f))\ge L_{\rm cl}\) cannot yield a contradiction: (6) shows that the lower bound never exceeds the entire allowed archimedean loss.

This is not evidence that the actual root diameter is small. It says only that the presently recorded *lower bound* is too weak at this scale. A successful height argument must therefore do at least one of the following:

1. strengthen the local cluster lower bound beyond (2), using further marked-witness incidence information; or
2. improve the archimedean comparison, or prove a positive lower bound for the witness-skeleton height that interacts nontrivially with the multiplicity profile; or
3. derive an independent upper bound on \(h_{\rm diam}(W_\alpha)\).

The three-label/interior-root restrictions in `centroid_two_label_obstruction.md` do not by themselves supply any of these missing estimates. No full proof or counterexample follows from this audit.