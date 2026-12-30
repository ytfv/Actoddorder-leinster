# S-unit anchor collision test and the finite trace-component target

Status: a finite-prime-support collision criterion requiring only three anchor brackets, and an exact algebraic-geometric formulation of the desired trace-varying component. No actual short family of required size or cofinal nonconstant projective trace component has been constructed.

## 1. Three-anchor S-unit test for a short relative relation

Use the previously verified mathematical projective collision bridge (the SL₂ shear conjugacy is also certified in Lean). Fix F, slope n, word radius L, and distinct formal right cyclic cosets in \(\bar F*\langle t\rangle\) represented by short words \(w_i\). Evaluate \(X_i\), put \(y_i=X_i(1,n)^t\), and write \(\Delta_{ij}=\det(y_i,y_j)\). A zero off-diagonal determinant gives \(\ell_F(n)\le2L\).

The following is weaker than requiring finitely many determinant **values**: allows arbitrary S-unit powers at every prime in an arbitrarily large finite set. Pick three anchor indices 0,1,∞. If any anchor determinant vanishes, the target already holds. Otherwise suppose for every other i the six anchor brackets used below are nonzero, and their values, after any per-vector nonzero rational rescaling, lie in a multiplicative subgroup \(\Gamma\le\mathbb Q^\times\) of finite rank s (it suffices that the indicated ratios lie in Γ). Normalize the three anchor lines by PGL₂(Q) to 0,1,∞. The coordinate of the i-th line is a cross ratio
\[
r_i=\frac{\Delta_{0i}\Delta_{1\infty}}{\Delta_{0 1}\Delta_{i\infty}}
\]
with the sign convention of the ordered columns; the Plücker identity gives
\[
1-r_i=\frac{\Delta_{0\infty}\Delta_{i1}}{\Delta_{0 1}\Delta_{i\infty}}
\]
(up to equivalent simultaneous sign conventions; with these displayed conventions the identity follows from \(\Delta_{01}\Delta_{i\infty}-\Delta_{0i}\Delta_{1\infty}+\Delta_{0\infty}\Delta_{1i}=0\), noting \(\Delta_{i1}=-\Delta_{1i}\)). Both are nonzero unless the i-th line equals an anchor.

Hence \(r_i,1-r_i\in\Gamma\). The [Beukers–Schlickewei theorem, Acta Arithmetica 78 (1996), Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf) bounds the solutions of \(x+y=1\) in a multiplicative subgroup of (C×)² of rank R by \(2^{8R+8}\) (indeed also its Q-closure). For Γ×Γ the rank is 2s. Therefore there are at most \(2^{16s+8}\) non-anchor lines, provided there are no projective collisions. More than
\[
\boxed{\quad 3+2^{16s+8}\quad}
\]
distinct formal cosets with this anchor-support condition forces an exact determinant zero and hence \(\ell_F(n)\le2L\).

This criterion only uses brackets of each candidate with three anchors and fixed anchor brackets, not all candidate-pair brackets. Rescalings cancel from the cross ratios. If support is a finite set S of rational primes, one may take \(\Gamma=\{\pm\prod_{p\in S}p^{m_p}:m_p\in\mathbb Z\}\), rank s=|S|; no height restriction on those powers is needed.

**Correction to common sign convention:** the coordinate formula above is chosen so 0→0,1→1,∞→∞. For vectors y_0=(1,0), y_1=(1,1), y_∞=(0,1), y_i=(1,r), one has Δ_0i=r, Δ_i1=1−r, and the remaining displayed anchor factors are 1, verifying the signs directly.

## 2. A constructive one-coordinate family and the precise second-coordinate failure

For one fixed generator f moving v_n, reciprocal shifted slopes of \(W_n(k) f v_n\) are \(k+\eta\) with \(\eta=a/b\in\mathbb Q\) in lowest terms, as in the earlier exact projective interpolation. If \(\eta\ne0\), include the prime divisors of a,b and a further prime P not dividing b in S. For every positive multiple j of the multiplicative order of P modulo b, take
\[
k_j=a(P^j-1)/b\in\mathbb Z.
\]
Then the actual reciprocal coordinate \(k_j+\eta=(a/b)P^j\) is an S-unit, with arbitrarily many distinct formal short cosets. If b=1 the congruence is automatic; if η=0 use positive integer powers directly. Thus constructing arbitrarily many short orbit points with one S-unit coordinate is easy and does not require H-density.

It does not supply a collision: normalizing an actual three-anchor frame requires the complementary coordinate \(1-r\) to be an S-unit too. That is precisely the nontrivial two-variable unit equation, with finitely many solutions in fixed support. Enlarging S with each new prime factor of \(1-r\) enlarges the bound exponentially and gives no demonstrated cardinality gain. For two different one-layer progressions \(k+\eta_f\) and \(l+\eta_g\) to overlap requires \(\eta_f-\eta_g\in\mathbb Z\); the short NIU cone estimates make this difference smaller than one in absolute value, so overlap would be the very determinant-zero collision already sought.

This explains an actual limitation of a prime-support construction: one linear coordinate can be made arbitrarily multiplicatively sparse by elementary arithmetic, but simultaneous support of its complementary coordinate needs a new group mechanism. No such mechanism follows from local density or finite trace pinning alone in the present argument.

## 3. Exact trace-component target and why increasing prime support of stages does not create it automatically

Recall the cross-prime data q, a fixed l∈H with \(v_q(\operatorname{tr}l)<0\), a fixed g≠e, and fixed d. Choose m such that \(m(-v_q(\operatorname{tr}l))>\log_q d\). By the previous single-trace pinning theorem, all sufficiently late fg stages J admit no degree-d representation over any algebraic extension of Q_q satisfying
\[
\rho(g)\ne I,\qquad \operatorname{tr}\rho(l^m)\text{ integral}.
\]

The finite algebraic target on a stage is: find an irreducible component of its representation scheme whose nonempty open locus \(\rho(g)\ne I\) has **nonconstant** trace function \(\rho\mapsto\operatorname{tr}\rho(l^m)\). Such a component would immediately give a forbidden q-integral point. Indeed Chevalley's theorem says an infinite constructible image in the affine line over \(\overline{\mathbb Q}\) is cofinite; choose an ordinary integer value outside the finitely many exclusions, and a point of its fiber over the algebraic closure. Embed the finite coefficient field into \(\overline{\mathbb Q_q}\). No uniform bound on the field-extension degree is needed, since the exact pinning uses fixed representation degree over a valued-field ultraproduct, not fixed local coefficient field.

Merely increasing the set of denominator primes of J does not prove existence of such a component. A single finite pinning stage K already imposes polynomial relator constraints on the trace of the fixed l^m. Adding more generators and new denominator primes to get J⊃K cannot remove those constraints on restriction. Modular reductions at new good primes of the natural rational representation do not vary the fixed rational trace in characteristic-zero lifts automatically. Similarly the independent prime labels of generic orbit determinant values from the earlier CRT construction give freedom in **multiplicative** assignments but not a solution of the additive Plücker equations preserving all equal-difference labels. That additive system is exactly where the finite trace obstruction must be overcome.

Thus the component criterion and the S-unit anchor criterion are two precise targets: the latter directly gives the requested relative relation, the former gives a nonstandard bounded-degree representation. No actual component or short-word family satisfying them under the full hypothesis has been constructed.
