# Independent audit of the critical-witness lift and the next quotient obstruction

**Status:** The proof of \(\delta\ge2q\) in `critical_witness_coefficient_lift.md` passes the independent algebraic and valuation checks below. This note supplies one normalization detail explicitly and identifies an exact obstruction to the naive next lift. It does not prove a stronger deficiency bound.

## 1. Normalization detail in the two-cluster reduction

Let \(q=p^a\parallel n\), \(N=n/q\), and suppose \(q\le\delta<2q\). The Frobenius quotient gives \(N\equiv1\pmod p\), since its deficiency is one. The case \(N=2\) is therefore impossible, so \(N\ge3\).

The p-adic two-cluster partition has masses \(q(N-1)\) and \(q\). The maximum multiplicity satisfies
\[
M=n-\delta>q(N-2)\ge q.
\]
It cannot lie in the cluster of mass \(q\); hence a maximum-multiplicity root lies in the heavy cluster. We may translate that root to zero while retaining the light cluster as the unit residue class. In these coordinates
\[
\bar f=X^{q(N-1)}(X-1)^q,
\]
and every original witness for \(H_{n-q}f\) reduces to \(1\). This justifies using a unit critical witness \(w\) after the maximum-multiplicity root is anchored at zero.

## 2. Independent check of the exact coefficient identity

Write
\[
f(X)=X^{n-\delta}\sum_{i=0}^{\delta}\binom ni b_iX^{\delta-i},
\qquad b_0=1.
\]
The normalized Hasse equation at a witness \(w_i\) for \(H_{n-i}f\) is
\[
b_i=-\sum_{j<i}\binom ij b_jw_i^{i-j}.
\]
Thus all \(b_i\) are p-adic integers. At the unit witness \(w=w_q\), the two equations are
\[
\sum_{i=0}^{\delta}\binom ni b_iw^{\delta-i}=0,
\qquad
\sum_{i=0}^{q}\binom qi b_iw^{q-i}=0.
\]
Multiplying the second by \(\binom nq w^{\delta-q}\) and subtracting from the first gives exactly
\[
\left(\binom nq-1\right)w^\delta
=
\sum_{i=1}^{q-1}\binom ni
 \left(1-\binom{n-i}{q-i}\right)b_iw^{\delta-i}
+\sum_{i=q+1}^{\delta}\binom ni b_iw^{\delta-i}.
\tag{1}
\]
There is no missing \(i=q\) term: it cancels identically.

Put \(s=v_p(N-1)\ge1\). The three valuation estimates in the critical-witness note are valid:

- From
  \[
  \binom{qN}{q}
  =N\prod_{h=1}^{q-1}\left(1+\frac{q(N-1)}h\right),
  \]
  every factor differs from one by valuation at least \(s+1\). Hence
  \(v_p(\binom nq-1)=s\), while \(\binom nq\) is a unit.
- For \(1\le i<q\), the analogous product for
  \(\binom{q(N-1)+(q-i)}{q-i}\) gives
  \(v_p(1-\binom{n-i}{q-i})\ge s+1\).
- For \(1\le r<q\), the identity
  \[
  \binom n{q+r}\binom{q+r}{q}
  =\binom nq\binom{q(N-1)}r
  \]
  shows \(v_p\binom n{q+r}\ge s+1\): the two displayed factors on the left other than the target binomial are p-adic units, and
  \(v_p\binom{q(N-1)}r\ge a+s-v_p(r)\ge s+1\).

If \(\delta<2q\), every index in the second sum of (1) is \(q+r\) with \(1\le r<q\). All terms on the right therefore have valuation at least \(s+1\), whereas the left has valuation exactly \(s\), since \(w\) is a unit. This contradiction proves \(\delta\ge2q\). This audit uses the quotient/cluster theorem as an input; it does not claim to formalize that algebraization and specialization bridge in Lean.

## 3. Why the obvious second marked-witness lift is unavailable

In the exceptional quotient, after putting the heavy root at zero and the light root at one, the degree-\(N\) quotient is
\[
S(X)=X^{N-1}(X-1)=X^N-X^{N-1},
\qquad N\equiv1\pmod p.
\]
For \(1\le\ell\le N-1\),
\[
H_{N-\ell}S
=\binom N\ell X^\ell-\binom{N-1}{\ell-1}X^{\ell-1}.
\tag{2}
\]
If \(\ell\bmod p\in\{2,\ldots,p-1\}\), Lucas' theorem makes **both** coefficients zero: the lowest base-\(p\) digit of \(N\) is \(1\), while that of \(N-1\) is \(0\). Thus
\[
\boxed{H_{N-\ell}S\equiv0}
\qquad\bigl(\ell\bmod p\in\{2,\ldots,p-1\}\bigr).
\tag{3}
\]
For odd \(p\), the first example is \(\ell=2\):
\[
H_{N-2}S=\binom N2X^2-(N-1)X\equiv0\pmod p.
\]
Consequently, the quotient supplies no residue-class information at the original index \(2q\) (nor at any \(q\ell\) with \(\ell\bmod p\in\{2,\ldots,p-1\}\)). It is invalid to infer that the witness for \(H_{n-2q}f\) lies in the heavy or light cluster from this quotient derivative: the reduced derivative is the zero polynomial.

This is an exact obstruction to the proposed iteration “the witness at \(q\) lies in the light cluster, so the witness at \(2q\) lies in the other cluster.” The second premise is absent in characteristic \(p\). For \(p=2\), (2) still gives a useful case split: if \(N\equiv1\pmod4\), then \(H_{N-2}S=0\); if \(N\equiv3\pmod4\), then \(H_{N-2}S=X^2\), whose only root is the heavy class. Thus even in the dyadic case the next marker is not uniform.

## 4. Research consequence

The bound \(\delta\ge2p^{v_p(n)}\) is genuinely uniform in the number of distinct roots, but is still a lower bound. It does not give the upper bound \(\delta<q_{\max}\) requested as an alternative in the problem, nor does it force a \(Y_k\ne0\).

The Euler–beta capacity lemma in `reduced_euler_beta_witness_capacity.md` supplies a different kind of information: at each actual nonzero root of multiplicity \(m\), at least \(m\) reduced Hasse jets of \(H_Mf\) are nonzero. A possible next attack is to combine that rootwise jet budget with the *nested* p-adic cluster tree, not with only the first quotient. The missing ingredient is a valid cluster-level interpolation inequality that retains the individual original labels and the valuations of the Schur minors. No such inequality is proved here.


## 5. The first guaranteed later marker is at \(\ell=p^s\), not \(\ell=2\)

The vanishing in (3) does not mean that the exceptional quotient has no later marked derivative. Write
\[
N-1=p^s u,\qquad p\nmid u.
\]
At \(\ell=p^s\), Lucas' theorem gives
\[
\binom N{p^s}\equiv u\pmod p,\qquad
\binom{N-1}{p^s-1}\equiv0\pmod p.
\]
Therefore
\[
\boxed{
H_{N-p^s}S\equiv uX^{p^s}\pmod p.
}
\tag{4}
\]
This derivative is nonzero and has the unique root \(0\), the heavy quotient-root class. Consequently, whenever \(q p^s\le\delta\), every original witness for \(H_{n-q p^s}f\) reduces to the heavy p-adic cluster.

After removing the anchored maximum-root factor \(X^M\), the remaining \(Q\)-mass in that heavy cluster is
\[
q(N-1)-M=q(N-1)-(qN-\delta)=\delta-q.
\]
The corresponding reduced jet index is
\[
j_*= \delta-q p^s,
\]
and, because \(p^s\ge2\),
\[
0\le j_*<\delta-q.
\]
Thus this later marked zero lies **inside** the controlled initial jet block of the heavy cluster. If \(\beta\) is the actual original witness in that cluster, then the cluster estimate (18) and the tail-cancellation identity (23), applied at \(\beta\) with \(W=\delta-q\), give a second exact p-adic relation.

This is the best current route beyond \(\delta\ge2q\): combine the unit-witness identity at the light root (index \(\delta-q\)) with the heavy-cluster marked tail cancellation at \(j_*=\delta-q p^s\). The two marked roots need not be the same, so they must be coupled through the common coefficients of \(Q\), not by pretending that one root witnesses both derivatives. No contradiction from this pair has yet been proved.


### Applying the heavy-cluster marker: the witness-at-zero split

For \(\ell=p^s\) and \(j_*=\delta-qp^s\), let \(w_*\) be an original witness for \(H_{n-qp^s}f\). It reduces to the heavy residue class by (4).

There are two exact cases, which must not be conflated:

- If \(w_*=0\), the anchored maximum root itself is the witness. Then
  \[
  H_{M+j_*}f(0)=q_{j_*}=0.
  \]
  The binomial coefficient is nonzero in characteristic zero, so \(q_{j_*}=0\), equivalently \(H_{j_*}R(0)=0\). This is a forced zero coefficient of \(Q\), with no nonzero-root Pascal normalization.
- If \(w_*=\beta\ne0\), then \(\beta\) is an actual root of \(Q\) in the heavy cluster. The remaining \(Q\)-mass in that cluster is \(W=\delta-q\), and \(0\le j_*<W\). The cluster jet estimate and the integer Pascal transform (21) apply at \(\alpha=\beta\). Since \(H_{j_*}R(\beta)=0\), the high tail
  \[
  B_{j_*}(\beta)=
  \sum_{h=q(p^s-1)}^{qp^s}
  \binom Mh\,\beta^{j_*+h}H_{j_*+h}Q(\beta)
  \]
  must cancel the low block \(A_{j_*}(\beta)\). In particular,
  \[
  v_p(B_{j_*}(\beta))\ge
  \min_{0\le h<q(p^s-1)}
  \left(
  v_p\binom Mh+
  v_p\!\left(\beta^{j_*+h}\right)
  +(W-j_*-h)t
  \right).
  \tag{5}
  \]
  Here \(W-j_*=q(p^s-1)\). The bound is the direct termwise valuation estimate; it retains the actual witness \(\beta\) and does not replace the cluster by a coincident root.

Thus the first later marker gives a genuine dichotomy: a vanishing coefficient \(q_{j_*}\), or a nonzero heavy-cluster root satisfying the second tail-cancellation equation (5). The light marker at \(q\) gives the separate critical-witness identity (9). Coupling these two cases through the common coefficients of \(Q\) is the outstanding step. In the witness-at-zero case, any such coupling must use the exact coefficient equation \(q_{j_*}=0\), not a division by \(\beta\).


## 6. The full Lucas family of heavy-cluster markers

The first later marker in §5 is part of a larger exact family. Write
\[
N-1=p^s u,\qquad p\nmid u.
\]
For any integer \(r\) with
\[
1\le r\le u,\qquad \binom ur\not\equiv0\pmod p,
\]
put \(\ell_r=rp^s\). The deficiency-one quotient
\(S(X)=X^{N-1}(X-1)=X^N-X^{N-1}\) satisfies
\[
S^{[N-\ell_r]}(X)
=\binom N{\ell_r}X^{\ell_r}
 -\binom{N-1}{\ell_r-1}X^{\ell_r-1}.
\]
Lucas gives
\[
\binom N{rp^s}\equiv\binom ur\not\equiv0\pmod p,
\qquad
\binom{N-1}{rp^s-1}\equiv0\pmod p,
\]
because the lower \(s\) base-\(p\) digits of \(N-1\) are zero, while those of \(rp^s-1\) are all \(p-1\). Hence
\[
\boxed{
S^{[N-rp^s]}(X)\equiv\binom ur X^{rp^s}\pmod p.
}
\tag{6}
\]
This is a nonzero monomial, so its only root is the heavy quotient root \(0\).

Consequently, for every such \(r\) with
\[
q r p^s\le\delta,
\tag{7}
\]
the original zero-cover witness for complementary index \(k_r=q r p^s\) must reduce to the heavy p-adic residue class. Let
\[
j_r=\delta-q r p^s,\qquad W=\delta-q,
\]
where \(W\) is the remaining \(Q\)-mass in the heavy residue class after removing the anchored maximum root. Since \(r p^s\ge2\),
\[
0\le j_r<W,\qquad W-j_r=q(rp^s-1).
\tag{8}
\]
There are again two exact possibilities for the actual original witness \(w_{k_r}\):

- If \(w_{k_r}=0\), its Hasse equation forces the corresponding coefficient \(q_{j_r}\) of \(Q\) to vanish exactly.
- If \(w_{k_r}=\beta_r\ne0\), then \(\beta_r\) is a root of \(Q\) in the heavy residue class and
  \[
  H_{j_r}R(\beta_r)=0.
  \]
  The cluster jet bound and the integer Pascal transform (21) in reduced_euler_beta_witness_capacity.md therefore give the tail-cancellation constraint (23), now with the longer controlled block of length \(q(rp^s-1)\).

The number of available markers is governed by the base-\(p\) digits of \(u\): without the truncation (7), the number of \(r\in[1,u]\) with \(\binom ur\not\equiv0\pmod p\) is
\[
\prod_j(u_j+1)-1,
\]
where \(u=\sum_j u_jp^j\). This can be much larger than one, but the actual original witnesses may be different labels \(\beta_r\). Thus (6) gives many marked zeros in one *residue cluster*, not many zeros at one common root. A block-level interpolation theorem that combines the corresponding tail-cancellation constraints is still missing.

In the first unresolved dyadic band \(p=2\), \(s=1\), the first marker is \(k=2q\), and additional markers occur at \(k=2rq\) when \(\binom ur\) is odd and \(2rq\le\delta\). For odd \(p\), the first possible marker is at least \(pq\), so this family does not enter the strict third band \(\delta<3q\). This explains why it is relevant to the dyadic \(2q\)-and-beyond attack but does not replace the odd-prime third-band lift arguments.

**Limitation.** The conclusion that all these witnesses lie in the heavy residue class is exact. The stronger assertion that they lie at the same original root, or that their zero equations can be combined as if the whole cluster were one root of multiplicity \(W\), is not justified. The \(q+2\) marker-shadow example in prime_power_deficiency_q_plus_two_marker_shadow.md is an explicit warning that symmetric contributions from several roots in one cluster can cancel.


## 7. Appell explanation: why the first heavy marker is exactly \(p^s\)

The marker statement in §6 can be derived directly from the **integral normalized Appell sequence**, and this makes the obstruction below \(p^s\) explicit. Translate the maximum root to zero and write
\[
f(X)=\sum_{j=0}^n\binom nj b_jX^{n-j},\qquad
P_k(X)=\sum_{j=0}^k\binom kjb_jX^{k-j}.
\]
The p-adic integrality lemma gives \(b_j\in\mathcal O\), and
\[
f^{[n-k]}(X)=\binom nkP_k(X).
\tag{9}
\]
Since the binomial scalar is nonzero in the characteristic-zero field, every original witness \(w_k\) satisfies \(P_k(w_k)=0\) exactly.

In the exceptional quotient case \(N=1+p^su\), \(p\nmid u\), the first residue polynomial is
\[
\bar f(X)=X^{n-q}(X^q-1).
\]
The unique quotient centroid witness at index \(q\) lies at the light root \(1\); after scaling the actual witness to \(w_q=1\), the recurrence \(P_q(1)=0\) gives
\[
\bar b_q=-1.
\tag{10}
\]
For \(2\le\ell<p^s\), Lucas gives
\[
\binom N\ell\equiv0\pmod p.
\]
Therefore the coefficient \(\binom n{q\ell}b_{q\ell}\) of \(f\) is zero in the first residue polynomial regardless of \(\bar b_{q\ell}\). These \(b_{q\ell}\) are not fixed by \(\bar f\). If the witness at index \(q\ell\) is the light residue \(1\), then
\[
0=P_{q\ell}(1)
 \equiv\sum_{h=0}^{\ell}\binom{\ell}{h}\bar b_{qh}\pmod p.
\tag{11}
\]
The sequence
\[
\boxed{\bar b_{qh}=(-1)^h\quad(0\le h<p^s)}
\tag{12}
\]
satisfies all these equations simultaneously, because
\(\sum_{h=0}^{\ell}\binom{\ell}{h}(-1)^h=0\) for every \(\ell\ge1\). Thus the light root can remain a valid Appell witness at every lower q-multiple index \(2q,\ldots,q(p^s-1)\). This is an exact residue-level explanation of the failure of the proposed \(2q\)-heavy localization; merely dividing \(S^{[N-\ell]}\) by its first p-adic valuation would omit the free lift coefficients \(b_{q\ell}\).

At the first index \(\ell=p^s\), the situation changes. Lucas gives
\[
\binom N{p^s}\equiv u\ne0\pmod p,
\]
so the absence of an \(X^{n-qp^s}\) term in \(\bar f=X^{n-q}(X^q-1)\) forces
\[
\bar b_{qp^s}=0.
\]
Also, in characteristic \(p\), the only nonzero binomial coefficients
\(\binom{q p^s}{q h}\) for \(0\le h\le p^s\) occur at \(h=0,p^s\). Consequently
\[
P_{q p^s}(1)\equiv1+\bar b_{qp^s}=1,
\qquad
P_{q p^s}(0)=b_{qp^s}\equiv0.
\]
Among the two quotient roots \(0,1\), only the heavy root \(0\) can witness this index. The same argument with \(k=q r p^s\) and Lucas digits proves §6 for every \(r\) with \(\binom ur\not\equiv0\).

This establishes the exact frontier of the residue/Appell method: the lower indices can all be absorbed by the free sequence (12); the first forced heavy marker is \(q p^s\), and its later Lucas multiples. It still does not put those different heavy markers at a common original root. A block-level interpolation inequality is needed to combine them.


### Uniqueness of the all-light Appell branch

The sequence in (12) is not just a convenient compatible choice. It is **forced** if all the marked witnesses \(w_{q\ell}\), \(1\le\ell<p^s\), reduce to the light residue \(1\).

Indeed, modulo \(p\), Lucas gives
\[
P_{q\ell}(1)
=\sum_{h=0}^{\ell}\binom{\ell}{h}\bar b_{qh}.
\]
The coefficient of \(\bar b_{q\ell}\) is \(1\), so these equations are triangular. Starting from \(\bar b_0=1\), the unique solution is
\[
\bar b_{q\ell}=(-1)^\ell
\qquad(0\le\ell<p^s).
\tag{13}
\]
Equivalently, the binomial transform of the coefficient sequence \((1,-1,1,-1,\ldots)\) vanishes at every positive index in this range.

At \(\ell=p^s\), the coefficient comparison from \(\bar f=X^{n-q}(X^q-1)\) forces \(\bar b_{qp^s}=0\), while the same Lucas calculation gives
\[
P_{qp^s}(1)=1+\bar b_{qp^s}=1.
\]
Thus the all-light branch cannot continue through the first heavy marker. The exact dichotomy is:

- every lower marker may be assigned to the light residue class, but then its normalized Appell coefficients are uniquely prescribed by (13);
- the first marker \(qp^s\), whenever it lies in the zero-cover range, must be assigned to the heavy residue class.

This does not determine the higher \(p\)-adic digits of the coefficients in (13), and it does not put the successive heavy markers at one common original root. Those are precisely the remaining lift-level and block-interpolation issues.
