# Critical-witness coefficient lift: doubling the prime-power deficiency bound

**Status (29 December 2026).** Exact characteristic-zero lift obstruction, uniform in the number of distinct roots. It proves a stronger necessary condition on the deficiency, but it does not give an upper bound for \(\delta\) and does not solve the unrestricted Casas–Alvero conjecture. The proof uses the Frobenius quotient and p-adic cluster statements already recorded in this directory; those dependencies are written proofs, not yet assembled into one Lean theorem. The finite binomial identities in (9) and (13) are formalized in [CriticalWitnessLift.lean](CriticalWitnessLift.lean); the p-adic valuation steps and the quotient application are not yet formalized.

Let \(f\) be a hypothetical nontrivial monic Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency \(\delta=n-M\). Fix an exact prime-power divisor
\[
q=p^a\parallel n,\qquad N=n/q.
\]
A nontrivial candidate has \(N\ge2\): if \(n=q\), the established p-adic lower bound \(q\le\delta\) contradicts \(\delta<n\).

Then
\[
\boxed{\displaystyle \delta\ge2p^a=2q.}
\tag{1}
\]
In particular, this strengthens the established \(\delta\ge q\) to a bound independent of the number \(r\) of distinct roots.

## 1. Reduction to the exceptional two-cluster case

Suppose, for a contradiction, that
\[
q\le\delta<2q.
\tag{2}
\]
The lower inequality is the existing p-adic prime-power bound. Apply [frobenius_cluster_witness_descent.md](frobenius_cluster_witness_descent.md). Its characteristic-\(p\) quotient has degree \(N\), is nontrivial Hasse–Casas–Alvero, and has deficiency \(\delta_p\) with \(q\delta_p\le\delta\). Thus \(\delta_p=1\). A degree-\(N\) Hasse–CA polynomial of deficiency one has two roots with multiplicities \(N-1,1\); its order-\((N-1)\) Hasse derivative has its unique root at the centroid. Since \(p\nmid N\), that centroid can be a root only when
\[
N\equiv1\pmod p.
\tag{3}
\]
Put \(s=v_p(N-1)\), so \(s\ge1\).

The p-adic normalization in the quotient theorem therefore has exactly two residue classes, of original total multiplicities \\(q(N-1)\\) and \\(q\\). Since \\(N\\ge3\\) under (3), we have \\(M=n-\\delta>q(N-2)\\ge q\\). A maximum-multiplicity root therefore lies in the class of mass \\(q(N-1)\\), not in the class of mass \\(q\\). Translate that maximum root to \\(0\\), and scale a root in the other class to \\(1\\). The reduced polynomial is
\[
\bar f(X)=X^{q(N-1)}(X-1)^q.
\tag{4}
\]
The quotient centroid is the light root, so **every** original witness for the derivative of order \(n-q\), in particular a chosen witness \(w=w_q\), reduces to \(1\). Hence \(w\) is a p-adic unit.

This is the only place where the two-cluster hypothesis is used. The remainder is an exact lift calculation.

## 2. The exact critical-witness identity

Translate the maximum-multiplicity root to \(0\), as in (4), and write the binomial-normalized expansion
\[
f(X)=X^{n-\delta}Q(X),\qquad
Q(X)=\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},\qquad b_0=1.
\tag{5}
\]
All \(b_i\) are p-adic integers. Indeed, for each \(1\le i\le\delta\), choose a root witness \(w_i\) for the Hasse derivative of order \(n-i\). Its normalized equation is
\[
b_i=-\sum_{j=0}^{i-1}\binom ij b_jw_i^{i-j}.
\tag{6}
\]
All witnesses are roots and hence integral in the chosen normalization; (6) gives integrality inductively. The factor \(X^{n-\delta}\) gives the coefficient cutoff in (5).

At the critical index \(q\), the witness \(w=w_q\) is a common root of \(f\) and its Hasse derivative of order \(n-q\). Since \(w\) is a unit, the polynomial equation gives
\[
0=Q(w)=\sum_{i=0}^{\delta}\binom ni b_iw^{\delta-i}.
\tag{7}
\]
The Hasse-derivative equation, using
\[
\binom ni\binom{n-i}{n-q}
=\binom nq\binom qi,
\]
gives
\[
0=\sum_{i=0}^{q}\binom qi b_iw^{q-i}.
\tag{8}
\]
Multiply (8) by \(\binom nq w^{\delta-q}\) and subtract it from (7). The terms with index \(i=q\) cancel. For \(1\le i<q\), use
\[
\binom nq\binom qi=\binom ni\binom{n-i}{q-i}.
\]
The resulting identity is
\[
\boxed{
\left(\binom nq-1\right)w^\delta
=
\sum_{i=1}^{q-1}\binom ni
\left(1-\binom{n-i}{q-i}\right)b_iw^{\delta-i}
+
\sum_{i=q+1}^{\delta}\binom ni b_iw^{\delta-i}.
}
\tag{9}
\]
Every exponent in (9) is nonnegative, and every power of \(w\) has valuation zero. No truncation or approximation is used.

## 3. The valuation gap

Write \(v=v_p\), extended to the chosen p-adic number field.

**Lemma 1.**
\[
v\left(\binom{qN}{q}-1\right)=s.
\tag{10}
\]
Indeed,
\[
\binom{qN}{q}
=N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right).
\]
For every \(1\le h<q=p^a\), one has \(v(h)\le a-1\), so every correction factor differs from \(1\) by an element of valuation at least \(s+1\). The product is therefore \(1+\varepsilon\) with \(v(\varepsilon)\ge s+1\). Since \(p\nmid N\),
\[
\binom{qN}{q}-1=(N-1)+N\varepsilon
\]
has valuation exactly \(s\).

**Lemma 2.** For \(1\le i<q\),
\[
v\left(1-\binom{n-i}{q-i}\right)\ge s+1.
\tag{11}
\]
Use
\[
\binom{q(N-1)+(q-i)}{q-i}
=\prod_{h=1}^{q-i}\left(1+\frac{q(N-1)}h\right);
\]
again every denominator \(h\) is smaller than \(q\).

**Lemma 3.** For every \(1\le r<q\),
\[
v\binom n{q+r}\ge s+1.
\tag{12}
\]
The exact product identity
\[
\binom n{q+r}\binom{q+r}{q}
=\binom nq\binom{n-q}{r}
=\binom nq\binom{q(N-1)}r
\tag{13}
\]
proves this. By Lemma 1 and (3), \(\binom nq\) is a p-adic unit. Also \(\binom{q+r}{q}\) is a p-adic unit by Lucas' theorem: since \(r<q=p^a\), the base-\(p\) digits of \(q+r\) consist of the digits of \(r\) below position \(a\), together with a 1 at position \(a\). Finally,
\[
v\binom{q(N-1)}r
\ge v(q(N-1))-v(r)
=a+s-v(r)\ge s+1,
\]
because \(v(r)\le a-1\). This proves (12).

Now examine (9). Every term in its first sum has valuation at least \(s+1\) by Lemma 2, since \(b_i\) and \(w\) are integral/unit respectively. In its second sum write \(i=q+r\). Under (2), every such \(r\) satisfies \(1\le r<q\), so Lemma 3 shows that these terms too have valuation at least \(s+1\). The entire right side of (9) therefore has valuation at least \(s+1\).

But Lemma 1 says the left side has valuation exactly \(s\), since \(w\) is a unit. Contradiction. Thus (2) is impossible, proving (1).

## 4. Consequences and audit correction

For the family \(n=3\cdot2^a\), take \(p=2\), \(q=2^a\), \(N=3\). The theorem gives
\[
\boxed{\delta\ge2^{a+1}.}
\]
For instance, in degree \(24\), any hypothetical nontrivial CA polynomial must have \(\delta\ge16\), strengthening the previous lower bound \(\delta\ge8\).

Other immediate examples are
\[
\begin{array}{c|c|c}
n & q=p^{v_p(n)} & \text{forced deficiency}\\
\hline
12&4&\delta\ge8\\
36&9&\delta\ge18\\
30&5&\delta\ge10\\
105&7&\delta\ge14
\end{array}
\]
These are separate necessary bounds for the displayed prime-power factor.

**Audit correction to the first draft.** The initial version used only
\(v_p\binom{qN}{q+r}\ge a-v_p(r)\), which gave the weaker bound
\(q+p^{\max(0,a-s)}\). That estimate discarded the factor \(N-1\). Identity (13) retains it and supplies the extra \(s\) powers of \(p\), showing that *every* coefficient in the second sum of (9) is divisible by \(p^{s+1}\) throughout the full range \(q<i<2q\). The stronger conclusion \(\delta\ge2q\) replaces the earlier bound.

The new ingredient is (9): it compares the *same marked witness* in its root equation and its critical Hasse-derivative equation. It is not a binary-only descent-number argument, and it is independent of the number \(r\) of distinct roots.

**What it does not do.** It remains a lower bound on \(\delta\). The tensor-observability mechanism still gives an upper bound depending on the number of interior root labels, and that bound grows rapidly with that number. The result rules out the entire first exceptional layer \(q\le\delta<2q\), but does not prove that some \(Y_k\ne0\), does not derive \(\delta<q_{\max}\), and does not solve the unrestricted conjecture. The quotient theorem and this coefficient-lift theorem have not been assembled into Lean; no CI or formal verification is claimed.
