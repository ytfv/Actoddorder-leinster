# Redundant subcritical audit: the moment dichotomy at deficiency \(q+2\)

**Status (29 December 2026): redundant audit, not new progress.** For (q\ge3), the hypothesis \(\delta=q+2\) lies strictly inside \(\delta<2q\), which is already ruled out by [`critical_witness_coefficient_lift.md`](critical_witness_coefficient_lift.md). Consequently this calculation does **not** advance the known deficiency bound. It records what the order-\(q\) coefficient equation would force in that already-excluded subcritical branch, as a local consistency audit of the cluster expansion. It is not an exclusion of a new case and not a proof of the unrestricted conjecture.

## Theorem

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas--Alvero polynomial of degree \(n=qN\), where \(q=p^a\ge3\) is an exact prime-power divisor of \(n\), and let
\[
\delta=n-\max_i m_i=q+2.
\]
Assume the zero-cover equations \(Y_1=\cdots=Y_\delta=0\). Set
\[
u=N-1,\qquad b=v_p(u).
\]
The already established critical-witness lift theorem gives \(p\mid u\), so \(b\ge1\).

After the standard algebraization and two-cluster normalization at \(p\), the roots split into two residue blocks \(A,B\) of total multiplicities \(n-q=qu\) and \(q\). If \(\alpha\) is the maximum-multiplicity root in \(A\), then \(A\) consists of \(\alpha\), of multiplicity \(qu-2\), and exactly two further root occurrences. Write those two occurrences as \(\gamma_1,\gamma_2\), allowing \(\gamma_1=\gamma_2\) when one further root has multiplicity two. Normalize \(\alpha=0\), and put
\[
S=\gamma_1+\gamma_2,\qquad P=\gamma_1\gamma_2.
\]
Both \(\gamma_i\) have positive \(p\)-adic valuation. Then the order-\(q\) zero-cover equation forces
\[
\boxed{\min\{b,\ v_p(S),\ v_p(P)\}
       \text{ is attained by at least two of its three entries}.}
\tag{1}
\]
We use \(v_p(0)=+\infty\).

In particular, if \(v_p(\gamma_1)\ne v_p(\gamma_2)\), then
\[
\boxed{\min\{v_p(\gamma_1),v_p(\gamma_2)\}=v_p(N-1).}
\tag{2}
\]
If the two root deviations have equal valuation \(x\), the exact conclusion is instead
\[
\boxed{\min\{b,\ v_p(\gamma_1+\gamma_2),\ 2x\}
       \text{ is attained at least twice}.}
\tag{3}
\]
Thus an opposite-pair cancellation branch remains when the two deviations have equal valuation. The theorem does not assert that either deviation individually has valuation \(b\) in that branch.

## Proof

The two-block partition is the one from `prime_power_deficiency_two_cluster_obstruction.md`: since \(q\le\delta<2q\), all root labels lie in blocks of total weights \(qu\) and \(q\). The larger block has weight
\[
qu=(qu-2)+2,
\]
so it has precisely the stated two extra root occurrences. Because every root in \(B\) is a unit after the normalization \(\alpha=0\), and every difference between distinct roots in the same block has positive valuation, we have
\[
v_p(\gamma_1)>0,\quad v_p(\gamma_2)>0,
\]
and, for every \(\beta\in B\), \(v_p(\beta)=0\).

For \(i\in A\), all the factors in \(G_i(T)\) coming from \(A\setminus\{i\}\) reduce to \(1\), while the factors from \(B\) have total multiplicity \(q\). Consequently
\[
\overline{G_i(T)}=(1+\bar d_iT)^q
\]
with \(\bar d_i\ne0\). In characteristic \(p\), this is \(1+\bar d_i^{\,q}T^q\); hence \([T^q]G_i(T)\) is a unit for every \(i\in A\). Since \(Y_q=0\), some label \(\beta\in B\) satisfies
\[
g_{q,\beta}:=[T^q]G_\beta(T)=0.
\tag{4}
\]

Factor the contribution of the other roots of \(B\) as
\[
H_\beta(T)
=\prod_{\substack{\eta\in B\\\eta\ne\beta}}
 (1+(\beta-\eta)T)^{m_\eta}
=\sum_{s=0}^{q-m_\beta}h_sT^s.
\]
Then \(h_0=1\), and
\[
v_p(h_s)>0\qquad(s\ge1),
\tag{5}
\]
because every monomial contributing to a positive-degree coefficient contains at least one within-\(B\) difference.

The remaining factors of \(G_\beta\) are
\[
(1+\beta T)^{qu-2}
 (1+(\beta-\gamma_1)T)(1+(\beta-\gamma_2)T).
\]
Using
\[
(1+(\beta-\gamma_1)T)(1+(\beta-\gamma_2)T)
=(1+\beta T)^2-ST(1+\beta T)+PT^2,
\]
define
\[
A_\ell(\beta)
=[T^\ell]\Bigl((1+\beta T)^{qu-2}
 (1+(\beta-\gamma_1)T)(1+(\beta-\gamma_2)T)\Bigr).
\]
For \(\ell\ge1\), with binomial coefficients outside their natural range interpreted as zero, this gives the exact identity
\[
A_\ell(\beta)
=\binom{qu}{\ell}\beta^\ell
-S\binom{qu-1}{\ell-1}\beta^{\ell-1}
+P\binom{qu-2}{\ell-2}\beta^{\ell-2}.
\tag{6}
\]
The coefficient in the last term is an integer; for \(\ell=q\) it is a \(p\)-adic unit.

We need the following elementary binomial valuations:
\[
v_p\binom{qu}{q}=b,
\tag{7}
\]
\[
v_p\binom{qu}{\ell}\ge b+1
\qquad(1\le\ell<q),
\tag{8}
\]
\[
\binom{qu-1}{\ell-1}\in\mathbb Z_p^\times
\qquad(1\le\ell\le q),
\tag{9}
\]
and
\[
\binom{qu-2}{q-2}\in\mathbb Z_p^\times.
\tag{10}
\]
For (7), use
\[
\binom{qu}{q}
=u\prod_{h=1}^{q-1}\frac{qu-h}{h};
\]
each displayed factor is a \(p\)-adic unit since \(v_p(qu)>v_p(h)\). For (8), the identity
\[
\ell\binom{qu}{\ell}=qu\binom{qu-1}{\ell-1}
\]
gives
\[
v_p\binom{qu}{\ell}
\ge a+b-v_p(\ell)\ge b+1,
\]
as \(v_p(\ell)\le a-1\). For (9), the lowest \(a\) base-\(p\) digits of \(qu-1\) are all \(p-1\), so Lucas's theorem makes every binomial coefficient with lower argument less than \(q\) a unit. For (10), the lowest \(a\) digits of \(qu-2\) are those of \(q-2\), and Lucas gives the unit congruence \(1\).

Set
\[
\mu=\min\{b,v_p(S),v_p(P)\}.
\]
Since \(\mu\le b\), equations (6), (8), and (9), together with integrality of the last binomial coefficient, show that
\[
v_p(A_\ell(\beta))\ge\mu
\qquad(1\le\ell<q).
\tag{11}
\]
Indeed, the three summands in (6) have valuations at least \(b+1\), \(v_p(S)\), and \(v_p(P)\), respectively.

The coefficient equation (4) is
\[
0=A_q(\beta)+
  \sum_{s=1}^{q-m_\beta}h_sA_{q-s}(\beta).
\tag{12}
\]
Every index \(q-s\) in the sum lies between \(1\) and \(q-1\), because \(m_\beta\ge1\). By (5) and (11), every term in this sum has valuation strictly greater than \(\mu\). Therefore
\[
v_p(A_q(\beta))>\mu.
\tag{13}
\]

On the other hand, (6)--(10), and the fact that \(\beta\) is a unit, show that the three summands of \(A_q(\beta)\) have valuations **exactly**
\[
b,\qquad v_p(S),\qquad v_p(P).
\]
A non-Archimedean sum with a unique term of smallest valuation has that same finite valuation and cannot satisfy (13). Hence the minimum of these three valuations must be attained at least twice. This proves (1).

Finally, put \(x=v_p(\gamma_1)\) and \(y=v_p(\gamma_2)\). If \(x\ne y\), then
\[
v_p(S)=\min(x,y),\qquad v_p(P)=x+y>\min(x,y).
\]
The only way the minimum in (1) can be attained twice is therefore \(b=\min(x,y)\), proving (2). If \(x=y\), then \(v_p(P)=2x\) and \(v_p(S)\ge x\), so (1) becomes (3). \(\square\)

## Why this does not yet exclude \(\delta=q+2\)

The order-\(q\) equation controls the *first two elementary symmetric functions* of the two extra root occurrences, rather than pinning one root deviation as in the \(\delta=q+1\) argument. The equal-valuation alternative is genuine at the level of valuation data. For example, over \(\mathbb Q_p\) with uniformizer \(\pi=p\), the pairs
\[
(\gamma_1,\gamma_2)=(\pi,-\pi+\pi^2)
\quad\text{and}\quad
(\pi,-\pi+\pi^3)
\]
give respectively
\[
(v_p(\gamma_1),v_p(\gamma_2),v_p(S),v_p(P))
=(1,1,2,2),\quad (1,1,3,2).
\]
With \(b=3\) in the first case, or \(b=2\) in the second, condition (1) holds without either root deviation having valuation \(b\) in the first case. These are examples of admissible *valuation patterns*, not root configurations satisfying the full Casas--Alvero equations.

The local calculation is subordinate to the already-proved \(\delta\ge2q\) lift theorem, so it is **not** the next frontier. The genuinely open range begins at \(\delta\ge2q\). Any attempt to extend this cluster calculation there must first replace the two-block assumption: at \(\delta=2q\), the cluster containing the maximum root need not have weight \(n-q\), and the above factorization cannot simply be reused. The displayed valuation patterns explain why a one-root pinning ansatz would be unsafe, but they do not occur in a characteristic-zero CA counterexample under the stated subcritical hypotheses.

This audit supplies no new deficiency bound, no contradiction beyond the cited theorem, and no control uniform in the growing number of residue blocks once \(\delta\ge2q\). Do not count it as progress toward closing the unrestricted gap.
