# Two-block p-adic boundary lemma for the deficiency

**Status:** Exact necessary condition, proved from the audited p-adic coefficient bound. This strengthens the prime-power lower bound on the boundary range, but does not close the unrestricted Casas–Alvero gap.

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with a root of maximum multiplicity \(M=n-\delta\). For a prime \(p\), write
\[
P=p^a\parallel n,\qquad m=n/P.
\]
The existing p-adic argument gives \(\delta\ge P\). The following refinement applies when the deficiency is less than twice this full prime-power divisor.

## Theorem

If
\[
P\le\delta<2P,
\]
then
\[
\boxed{m\equiv1\pmod p.}
\]
Equivalently, if \(n/P\not\equiv1\pmod p\), then
\[
\boxed{\delta\ge2P.}
\]
This holds for every prime \(p\mid n\), not only for the largest prime-power divisor. Consequently, whenever \(2p^{v_p(n)}>\delta\), the corresponding cofactor \(n/p^{v_p(n)}\) must be \(1\pmod p\).

## Proof

Algebraize the finite root/witness incidence system over \(\overline{\mathbb Q}\), embed its number field into \(\overline{\mathbb Q}_p\), and translate a maximum-multiplicity root to \(0\). Scale so that all roots are \(p\)-adically integral and at least one nonzero root is a unit. This is the same algebraization and maximal-radius normalization used in [padic\_cluster\_depths.md](padic_cluster_depths.md).

Write
\[
f(X)=X^{n-\delta}Q(X),\qquad
Q(X)=X^\delta+q_1X^{\delta-1}+\cdots+q_\delta.
\]
The arbitrary-anchor Hasse recurrence in the cited p-adic audit gives integral normalized coefficients \(b_j\) with
\[
q_j=\binom nj b_j,\qquad b_j\in\mathcal O_{\overline{\mathbb Q}_p}.
\]
Therefore
\[
v_p(q_j)\ge v_p\binom nj\ge a-v_p(j)
\qquad(1\le j\le\delta).
\tag{1}
\]
The last inequality follows from
\(\binom nj=(n/j)\binom{n-1}{j-1}\).

Since \(P\le\delta<2P\), the only positive integer \(j\le\delta\) divisible by \(P=p^a\) is \(j=P\). Thus for every \(1\le j\le\delta\), \(j\ne P\), one has \(v_p(j)<a\), and (1) gives \(q_j\equiv0\pmod p\).

Moreover \(q_P\) is a \(p\)-adic unit. Otherwise every \(q_j\) would reduce to zero and \(\bar f=X^n\), contradicting the existence of a nonzero unit root in the chosen normalization. Hence
\[
\bar Q(X)=X^{\delta-P}(X^P+c),\quad c=\bar q_P\ne0,
\]
and therefore
\[
\bar f(X)=X^{n-P}(X^P+c).
\tag{2}
\]
In the algebraic closure of the residue field, choose \(\beta\ne0\) with \(\beta^P=-c\). Since the residue characteristic is \(p\) and \(P=p^a\),
\[
X^P+c=(X-\beta)^P.
\]
Writing \(m=n/P\), (2) becomes
\[
\bar f(X)=H(X)^P,\qquad H(X)=X^{m-1}(X-\beta).
\tag{3}
\]

Reduction preserves every Hasse root incidence: the original roots and selected witnesses are integral, and evaluation of the corresponding Hasse derivatives is an exact zero before reduction. Thus \(\bar f\) is Hasse–Casas–Alvero over the residue field.

For \(1\le k\le m-1\), Frobenius gives the polynomial identity
\[
(H^P)^{[Pk]}=(H^{[k]})^P.
\tag{4}
\]
The order-\(Pk\) Hasse derivative of \(\bar f\) has a common root with \(\bar f\). By (3) its only possible common-root labels are \(0\) and \(\beta\); by (4), \(H^{[k]}\) vanishes at one of these two roots. Hence \(H\) itself is Hasse–Casas–Alvero of degree \(m\).

But
\[
H^{[m-1]}(0)=-\beta\ne0,\qquad
H^{[m-1]}(\beta)=(m-1)\beta.
\]
The only roots of \(H\) are \(0,\beta\), so the order-\((m-1)\) Hasse derivative can share a root with \(H\) only if \(p\mid(m-1)\). This proves the theorem.

## Marked-witness information and the obstruction to immediate descent

In the exceptional branch \(p\mid(m-1)\), the one visible nonzero marked witness in the first residue reduction is the witness for index \(k=P\): the order-\((n-P)\) derivative reduces to \((H^{[m-1]})^P\), which is nonzero at \(0\) and zero at \(\beta\). Thus that witness must lie in the residue block of total multiplicity \(P\).

For every other \(1\le k\le\delta\), \(k\ne P\), the order \(n-k\) is not divisible by \(P\). Since \(\bar f=H^P\) is a polynomial in \(X^P\), its Hasse derivative of that order is **identically zero**. The first residue level therefore gives no location information at all for those marked witnesses: they may reduce into either block. In particular, it does not justify peeling off the \(P\)-block and declaring the degree-\((n-P)\) central factor to be a CA polynomial.

This is consistent with the hostile strict-Newton-face audit in [p\_plus\_one\_prefix\_ramification.md](p_plus_one_prefix_ramification.md): its exact residual trinomial
\[
Z^{19}+A Z^{14}+B Z^2
\]
(with the recorded \(p=19,L=5,d=14\) parameters) passes the terminal first-face witness tests while retaining an extra nonzero face term. The attempted inference from first-face conditions to a monomial deeper factor is false. A genuine continuation must use higher lifts and the simultaneous marked-witness equations, not just the first residue partition.

## Cross-prime boundary sieve

For each exact prime power \(P_p=p^{v_p(n)}\parallel n\), the theorem imposes
\[
\delta<2P_p\quad\Longrightarrow\quad
n/P_p\equiv1\pmod p.
\tag{5}
\]
For \(\delta=P\), where \(P\) is the largest prime-power divisor, this can impose additional conditions from other prime powers larger than \(P/2\). These are coupled arithmetic restrictions on the degree, but they are not always contradictory.

For example, \(n=30\), \(P=5\), \(\delta=5\) passes every condition in (5) that is activated: \(30/5=6\equiv1\pmod5\) and \(30/3=10\equiv1\pmod3\). The corresponding nonmonomial residue CA models really exist:
\[
H_5(X)=X^5(X-1)\quad\text{over }\mathbb F_5,\qquad
H_3(X)=X^9(X-1)\quad\text{over }\mathbb F_3.
\]
For each \(p=5,3\), \(H_p\) has multiplicity \(m-1\) at \(0\), so its Hasse derivatives of orders below \(m-1\) vanish at \(0\), while the order-\((m-1)\) derivative vanishes at \(1\) because \(p\mid m-1\). Thus each \(H_p\) is a genuine nonmonomial Hasse-CA polynomial, and \(H_p^p\) is also Hasse-CA. This is an exact obstruction to any argument that tries to rule out the exceptional degree using only separate first-level characteristic-\(p\) CA reductions.

## What this adds, and what remains open

- If the largest prime-power divisor \(P\) fails \(n/P\equiv1\pmod p\), the audited lower bound improves to \(\delta\ge2P\).
- If \(\delta<2P\), the entire first residue model is forced to the two-block Frobenius form (2), and the marked witness at index \(P\) is forced into the \(P\)-block.
- The remaining \(\delta-1\) marked witnesses are invisible at this residue level. The explicit characteristic-\(p\) models above show why first-level Frobenius descent alone cannot finish the exceptional branch.

This does **not** prove \(\delta<P\), does not close the Casas–Alvero conjecture, and does not exclude the exceptional congruence classes. The next viable target is a higher-lift inequality that couples the \(P\)-block witness with at least one of the otherwise invisible marked witnesses, while retaining the full independent-witness recurrence.
