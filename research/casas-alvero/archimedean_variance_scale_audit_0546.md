# Hostile audit: scale error in the Archimedean witness-variance bound

**Status (29 December 2026).** This note audits
\`archimedean_witness_variance.md\`. The matrix-compression variance contraction is correct, but its displayed witness-distance consequence (equation (5) there) drops a factor of \(\sqrt n\). An exact rational example realizes all local hypotheses used in that step (including a centroid root and one nontrivial high-derivative witness) and violates the displayed estimate. It is **not** a Casas–Alvero counterexample: the other high-derivative incidences are not asserted. A correct all-degree bound, using an additional zero-sum Cauchy–Schwarz step, is given below.

## 1. The missing factor

Keep the definitions in \`archimedean_witness_variance.md\`: \(V(P)\) is the **sum** of squared distances of the roots from their centroid, \(D\) is the root diameter, \(M=n-\delta\), and \(c\) is the centroid. The two valid estimates recorded there are
\[
V(f^{(n-k)})\leq\frac{k(k-1)}{n(n-1)}V(f),
\qquad
V(f)\leq\delta\left(1-\frac{\delta+1}{2n}\right)D^2.
\]
For a root \(w_k\) of \(f^{(n-k)}\), the elementary bound
\(|w_k-c|^2\leq V(f^{(n-k)})\) therefore gives
\[
|w_k-c|^2
\leq
\frac{k(k-1)}{n(n-1)}
\delta\left(1-\frac{\delta+1}{2n}\right)D^2.
\]
Since \(k\leq\delta\), the valid uniform consequence is
\[
\boxed{
|w_k-c|
\leq
\frac{\delta}{n}
\sqrt{\frac{n(\delta-1)}{n-1}
      \left(1-\frac{\delta+1}{2n}\right)}\,D.
}
\tag{1}
\]
The factor \(n\) inside the square root is missing from equation (5) of the current variance note. This is an algebraic substitution issue; it is not a question about the compression proof.

## 2. Exact rational stress test

Take \(M=10\), \(n=13\), \(\delta=3\), and
\[
f(X)=X^{10}\left(X^3-\frac{57}{2}X+\frac{55}{2}\right).
\]
Its distinct roots are \(0,1,u,v\), where \(0\) has multiplicity \(10\) and
\[
u+v=-1,\qquad uv=-\frac{55}{2}.
\]
Thus their centroid is \(c=0\), their diameter is \(D=\sqrt{111}\), and
\[
V(f)=1+u^2+v^2=57.
\]
The tenth Hasse derivative is
\[
f^{[10]}(X)
=286X^3-\frac{627}{2}X+\frac{55}{2}
=\frac12(X-1)(572X^2+572X-55).
\]
In particular, \(w_3=1\) is both a root of \(f\) and a root of \(f^{[10]}\). Also \(w_1=c=0\) is a root of \(f\), as required by the top derivative \(f^{[12]}\).

The derivative-root variance is exactly
\[
V(f^{[10]})=\frac{57}{26}
=\frac{3\cdot2}{13\cdot12}V(f),
\]
so the differentiation-contraction inequality is attained in this test. But the current equation (5) predicts
\[
|w_3-c|^2\leq
\left(\frac3{13}\right)^2
\frac2{12}\left(1-\frac4{26}\right)111
=\frac{3663}{4394}<1,
\]
whereas \(|w_3-c|^2=1\). The exact check is in
\`archimedean_variance_scale_audit_0546.py\`.

This polynomial does not satisfy the still-unchecked order-\(12\) / order-\(11\) complete zero-cover; it is **not** a counterexample to the Casas–Alvero conjecture. Its role is narrower and precise: it shows that the published per-derivative estimate does not follow from the displayed variance and diameter inequalities, even when the centroid itself is a root and the selected derivative witness is an actual root of \(f\). An additional argument using the rest of the CA witness system would be needed to recover any smaller bound.

## 3. Corrected witness bound

There is a useful refinement of the elementary estimate. Let the \(k\) roots of \(P=f^{(n-k)}\), counted with multiplicity, be \(\beta_1,\ldots,\beta_k\). They have centroid \(c\). If \(w_k=\beta_1\), then
\[
\sum_{j=2}^k(\beta_j-c)=-(w_k-c).
\]
Cauchy–Schwarz gives
\[
\sum_{j=2}^k|\beta_j-c|^2
\geq\frac{|w_k-c|^2}{k-1},
\]
and hence, for \(k\geq2\),
\[
|w_k-c|^2\leq\frac{k-1}{k}V(P).
\]
Combining with the variance contraction,
\[
|w_k-c|^2
\leq\frac{(k-1)^2}{n(n-1)}V(f).
\]
The case \(k=1\) is exact because \(w_1=c\). Using the existing root-diameter variance bound yields
\[
\boxed{
|w_k-c|\leq \rho_{n,\delta}D,\qquad
\rho_{n,\delta}
=(\delta-1)
\sqrt{\frac{\delta}{n(n-1)}
      \left(1-\frac{\delta+1}{2n}\right)}.
}
\tag{2}
\]
This is a valid all-degree estimate for every selected CA witness. It is stronger than the direct corrected consequence (1) by the factor \(\sqrt{(\delta-1)/\delta}\).

For the maximum-multiplicity root \(\alpha\), the centroid estimate
\[
|\alpha-c|\leq\frac{\delta}{n}D
\]
still holds. Thus the complete selected skeleton
\(W_\alpha=\{\alpha,w_1,\ldots,w_\delta\}\) satisfies
\[
\boxed{
\operatorname{diam}(W_\alpha)
\leq\varepsilon^\#_{n,\delta}D,\qquad
\varepsilon^\#_{n,\delta}
=\max\left\{\frac{\delta}{n}+\rho_{n,\delta},
                     2\rho_{n,\delta}\right\}.
}
\tag{3}
\]
In the sublinear range, \(\rho_{n,\delta}=O(\delta^{3/2}/n)\). In particular, this gives a rank-independent contraction when \(\delta=o(n^{2/3})\). It does **not** imply the previously claimed contraction for every \(\delta<n/2\).

If the existing finite-place all-anchor diameter theorem applies to this same skeleton, the height argument gives only
\[
h_{\rm diam}(\operatorname{Roots}(f))
\geq-\log\varepsilon^\#_{n,\delta}
\]
(and is informative when \(\varepsilon^\#_{n,\delta}<1\)). This remains a lower bound for the root-diameter height, not the upper bound needed for a contradiction.

## 4. Exact remaining obstacle

The variance-contraction theorem is a sound, root-count-independent ingredient. The claimed Archimedean witness radius and the subsequent numerical height bound in the current variance note need to be replaced by (1) or the sharper (2)–(3). To recover a stronger concentration one would need a genuinely CA-specific inequality using the **simultaneous** witness incidences for all high derivative orders; the current single-derivative variance calculation does not supply it.

Even after this correction, the global strategy still lacks an upper bound for the algebraic root-diameter height, or another lift-level relation forcing a contradiction. No unrestricted proof or characteristic-zero counterexample is claimed.
