# Independent exact audit of the archimedean witness-diameter estimate

**Status:** The current base branch now contains the all-degree archimedean estimate in all_anchor_witness_diameter.md, Section 3, as well as its product-formula consequence in Section 4. This file is therefore **not a claim of a new theorem**. It records an independent coefficient normalization and exact arithmetic cross-check, added on an isolated branch after the parallel result appeared upstream.

## 1. Independent recurrence

Translate a monic CA polynomial at an anchor root:
\[
P(Z)=Z^n+\sum_{j=1}^{n-1}c_jZ^j.
\]
Choose a common-root witness \(\beta_k\) for derivative order \(k\), put \(d_k=\beta_k-\alpha\), and let \(D\) be the diameter of the anchor and all chosen witnesses. The Hasse derivative equation gives
\[
c_k=-\sum_{j=k+1}^n\binom jk c_jd_k^{j-k},\qquad |d_k|\le D.
\]
With \(A=3nD/2\), descending induction gives
\[
|c_k|\le A^{n-k}.
\]
The single-step contraction is
\[
\sum_{s=1}^{n-k}\binom{k+s}{s}\left(\frac{D}{A}\right)^s
\le\sum_{s=1}^{n-k}\frac{(2/3)^s}{s!}<1.
\]
The last inequality follows from
\[
\frac23+\frac29+\sum_{s=3}^\infty 2(1/3)^s=1
\]
and the strict inequality \(s!>2^{s-1}\) for \(s\ge3\).

This gives the same root-radius estimate as the current base-branch proof: every root is within \(3nD\) of the anchor, and the full complex root diameter is at most \(6nD\).

## 2. Exact equivalence with the base-branch normalization

The current all-anchor note uses the binomially normalized reverse Taylor expansion
\[
f(\alpha+Z)=\sum_{k=0}^n\binom nk b_kZ^{n-k}.
\]
Its positive majorant is
\[
A_0=1,\qquad A_k=\sum_{j=0}^{k-1}\binom kj A_j.
\]
If \(B_n=1\) and
\[
B_k=\sum_{j=k+1}^n\binom jk B_j,
\]
then the two recurrences are related exactly by
\[
B_{n-k}=\binom nk A_k\qquad(1\le k<n).
\]
Thus the two coefficient inductions are the same recurrence under index reversal and binomial rescaling. The accompanying script checks this identity, both majorant inequalities, and the finite one-step contractions using only integers and rational numbers.

## 3. Exact audit

Running

    python3 research/casas-alvero/archimedean_witness_diameter_audit.py

checks all 7,140 pairs \((n,k)\) with \(2\le n\le120\). Every assertion is exact:
- the ordinary-coefficient descending recurrence is bounded by \((3n/2)^{n-k}\);
- the normalized recurrence is bounded by \((3/2)^k k!\);
- the two recurrences agree under the displayed binomial transformation;
- every finite contraction sum is strictly less than one.

The largest observed diagnostic value of \(B_k^{1/(n-k)}/n\) is approximately \(1.344565407404\), at \((n,k)=(120,111)\). This floating-point value is reported only as a diagnostic; it is not used in any assertion.

## 4. Scope and outstanding global obstruction

The p-adic equality of full-root and complete-witness diameters and the archimedean factor \(6n\) are already recorded in all_anchor_witness_diameter.md. The separate witness_diameter_height_scale_audit.md further proves that the currently recorded coarse cluster lower bound is below \(\log(6n)\), so that lower bound cannot overcome the archimedean loss. This audit does not improve that inequality and does not solve the height problem.

The outstanding issue remains an upper bound for the absolute projective height of the marked witness skeleton, or a new algebraic relation forcing a contradiction. No such bound is proved here. No new Lean verification is claimed; the local environment used for this audit has no lean/lake executable.
