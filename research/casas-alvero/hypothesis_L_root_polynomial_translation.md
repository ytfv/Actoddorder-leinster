# Hypothesis L: root-polynomial translation and exact remaining implication

Date: 2026-12-29

## Status

This note records an exact reformulation of the elementary-symmetric system in terms of Hasse derivatives of the root polynomial. It does not claim a proof or counterexample to Hypothesis L.

Work on the user's branch \`research/casas-alvero\` only.

## 1. Root-polynomial dictionary

Let
\[
P(X)=\prod_{k=1}^n(X-z_k),\qquad a_i=z_{j_i},
\]
with \(z_{j_1}=z_u=0\). By the Hasse-Taylor identity,
\[
P(a_i+T)=\prod_{k=1}^n(T-(z_k-a_i))
=\sum_{h=0}^n(-1)^{n-h}e_{n-h}((z_k-a_i)_k)T^h.
\]
Consequently, with \(d_i=n-i\),
\[
P^{[i]}(a_i)=(-1)^{d_i}E_i,\qquad
P^{[i-1]}(a_i)=(-1)^{d_i+1}F_i.
\]
In particular,
\[
E_i=0\iff P^{[i]}(a_i)=0.
\]
Thus a nonzero common zero of \(E_2,\ldots,E_{n-1}\) is exactly a non-power polynomial \(P\) with a labelled root at zero of multiplicity at least two, and with the selected common-root witnesses \(a_i\) for all Hasse derivatives of orders \(i=2,\ldots,n-1\). The unused label \(u\) is the second zero root label.

The all-ones fibre has the exact derivative form
\[
Q_{i,\mathbf 1}
=(1-a_i)E_i+F_i
=(-1)^{d_i}\big((1-a_i)P^{[i]}(a_i)-P^{[i-1]}(a_i)\big).
\]
Hence the premise that the origin is isolated for \(Q_{\mathbf 1}\) says that the simultaneous adjacent-Hasse relation
\[
P^{[i-1]}(a_i)=(1-a_i)P^{[i]}(a_i),\quad 2\le i\le n-1,
\]
has no sufficiently small nonzero root-configuration solution in the slice with two labelled roots fixed at zero.

The desired conclusion, by Ghosh Theorem 5.2, is equivalent to saying that the selected Hasse-witness equations \(P^{[i]}(a_i)=0\) have no nontrivial root configuration in that slice. The missing step is therefore a rigidity theorem converting the adjacent-Hasse relations on nearby configurations into exclusion of the exact simultaneous Hasse-witness configuration.

## 2. Why this is not a direct derivative recurrence

For a fixed polynomial \(P\), the values \(P^{[i]}(a_i)\) and \(P^{[i-1]}(a_i)\) are linked by the Hasse-Taylor expansion at \(a_i\), but the centres \(a_i\) vary with \(i\) and are themselves roots of \(P\). The standard Appell relation
\[
(P^{[r]})'= (r+1)P^{[r+1]}
\]
relates derivatives at the same point; it does not relate evaluations at the different selected roots \(a_i\). A proof must exploit the common root polynomial to bridge those distinct centres.

Likewise, the isolatedness of the adjacent-Hasse system is a local statement about its zero scheme at the origin. It does not, by itself, imply that the homogeneous witness system has empty projective zero locus. The abstract blow-up model in \`hypothesis_L_blowup_first_order_obstruction.md\` remains a warning against using only degree shifts and first-order deformation data.

## 3. Exact target for a new lemma

A sufficient new statement would be:

> Let \(P(X)=\prod_{k=1}^n(X-z_k)\) over \(\mathbb C\), with two labelled roots \(z_{j_1}=z_u=0\). Choose labelled roots \(a_i=z_{j_i}\), \(2\le i\le n-1\). If \(P^{[i]}(a_i)=0\) for every \(i\), then the adjacent-Hasse system
> \[
> (1-a_i)P^{[i]}(a_i)-P^{[i-1]}(a_i)=0
> \]
> cannot have the origin as an isolated zero in the corresponding root-coordinate slice unless all \(z_k=0\).

This is exactly the special elementary-symmetric rigidity needed to close the implication. It is not established here. In particular, the statement must be proved using identities coupling the different centres \(a_i\); treating the Taylor coefficients at different centres as independent would be invalid.

## 4. Audit

- The signs follow from the coefficient of \(T^h\) in \(P(a_i+T)\).
- \(F_i\) is the coefficient associated with \(h=i-1\), not \(h=i\).
- The two zero labels give a double root at zero; the remaining coordinates are precisely the free root coordinates.
- This is a reformulation, not an independent proof of the missing implication.
- No counterexample word, unused index, grid point, or analytic arc for the actual elementary-symmetric family is asserted.
