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
