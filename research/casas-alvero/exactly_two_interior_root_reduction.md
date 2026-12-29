# Exactly two interior root labels: a new algebraic reduction

**Status: proved reduction; proposed universal coprimality lemma remains open.** This is an independent arbitrary-degree attack on the unrestricted characteristic-zero problem. It is not a proof that the exactly-two-interior case is impossible, and it is not a proof of the Casas–Alvero conjecture.

## 1. Geometric starting point

Use the current branch theorem that every nontrivial characteristic-zero Casas–Alvero polynomial has at least two distinct root labels in the relative interior of the convex hull of its root labels. Suppose, for this section, that it has **exactly** two such labels.

Translate the centroid to zero and write
\[
 f(X)=\sum_{j=0}^{n}\binom nj b_jX^{n-j},\qquad b_0=1,\quad b_1=0.
\]
The derivative of order \(n-1\) has the unique root zero, and the Casas–Alvero condition makes zero a root of \(f\); hence \(b_n=0\). The normalized derivative of order \(n-m\) is
\[
 F_m(X)=\sum_{j=0}^{m}\binom mj b_jX^{m-j}.
 \tag{1}
\]
Let \(M\) be the maximum root multiplicity and put \(\delta=n-M\). For every \(1\le m\le\delta\), the derivative order \(n-m\) is at least \(M\). The convex-hull witness lemma already proved in the branch says that a boundary root cannot witness such a derivative. Thus the witness for (1) must be one of the two interior labels, say \(0\) and \(z\), with \(z\ne0\).

The all-root pairwise Pascal inequality in the shared research branch says that for any two distinct root labels \(a_i,a_j\), if \(q_i,q_j\) count their assigned high-order witnesses, then
\[
m_i+m_j+q_i+q_j\le n.
\]
Here the boundary-witness lemma forces every one of the \(\delta\) high-order witnesses to be one of the two interior labels \(0,z\). Thus \(q_0+q_z=\delta\), and the inequality gives
\[
m_0+m_z+\delta\le n,\qquad\text{hence}\qquad m_0+m_z\le M.
\]
In particular, neither \(0\) nor \(z\) can have multiplicity \(M\), because the other is a distinct root of positive multiplicity. Therefore a maximum-multiplicity root is a third, boundary label \(c\ne0,z\). Scale by \(c\), so that the three distinguished labels are \(0,z,1\), with \(z\ne0,1\).

Also \(\delta\ge2\): if \(\delta=1\), the multiplicities are \(n-1\) and \(1\) at only two labels, whose weighted centroid is not either label, contradicting the already-established fact that the centroid is a root.

## 2. The triangular witness data

Let
\[
 T=\{m\in\{2,\ldots,\delta\}:b_m\ne0\}.
\]
Define integers \(u_0,\ldots,u_\delta\) by
\[
 u_0=1,\qquad u_1=0,\qquad
 u_m=\begin{cases}
 -\displaystyle\sum_{j=0}^{m-1}\binom mj u_j,&m\in T,\\[1ex]
 0,&m\notin T.
 \end{cases}
 \tag{2}
\]
For \(m\in T\), zero cannot witness (1), so \(z\) does. Substituting \(F_m(z)=0\) and dividing by \(z^m\) gives exactly (2) with \(u_j=b_j/z^j\). For \(m\notin T\), \(b_m=0\). Therefore
\[
 b_j=u_jz^j\qquad(0\le j\le\delta).
 \tag{3}
\]

For \(m>\delta\), the derivative order \(n-m\) is less than \(M\), so the root \(1\), of multiplicity \(M\), is automatically a witness. Thus
\[
 F_m(1)=\sum_{j=0}^{m}\binom mjb_j=0
 \qquad(\delta<m\le n).
 \tag{4}
\]
For \(0\le m\le\delta\), put
\[
 s_m(z)=\sum_{j=0}^{m}\binom mj u_jz^j.
 \tag{5}
\]
The Taylor expansion at \(1\), with the derivative orders indexed as in (1), is
\[
 f(1+Y)=\sum_{m=0}^{n}\binom nm F_m(1)Y^{n-m}.
 \tag{6}
\]
Equations (3)–(5) show that only the terms \(m\le\delta\) remain in (6).

## 3. Two explicit integer polynomials

Evaluating (6) at \(Y=-1\), using \(f(0)=0\), and interchanging the finite sums gives
\[
0=\sum_{m=0}^{\delta}(-1)^{n-m}\binom nm s_m(z)
 =(-1)^{n+\delta}
   \sum_{j=0}^{\delta}\binom nj\binom{n-j-1}{\delta-j}u_jz^j.
\]
Here the last equality is the elementary partial-binomial identity
\[
\sum_{m=j}^{\delta}(-1)^{n-m}\binom nm\binom mj
=(-1)^{n+\delta}\binom nj\binom{n-j-1}{\delta-j}.
\]
Define
\[
\boxed{
 A_{n,\delta,T}(Z)=
 \sum_{j=0}^{\delta}
 \binom nj\binom{n-j-1}{\delta-j}u_jZ^j.
}
 \tag{7}
\]
Then \(A_{n,\delta,T}(z)=0\).

Next evaluate (6) at \(Y=z-1\), using \(f(z)=0\). Substitute (5), write \(m=j+\ell\), and factor the nonzero scalar \((z-1)^{n-\delta}\). This gives
\[
0=(z-1)^{n-\delta}B_{n,\delta,T}(z),
\]
where
\[
\boxed{
 B_{n,\delta,T}(Z)=
 \sum_{j=0}^{\delta}\binom nj u_jZ^j
 \sum_{\ell=0}^{\delta-j}
 \binom{n-j}{\ell}(Z-1)^{\delta-j-\ell}.
}
 \tag{8}
\]
Since \(z\ne1\), we obtain
\[
\boxed{A_{n,\delta,T}(z)=B_{n,\delta,T}(z)=0.}
 \tag{9}
\]
This is an exact necessary condition for the exactly-two-interior-label case. All coefficients in (7) and (8) are integers, and
\[
 A_{n,\delta,T}(0)=B_{n,\delta,T}(0)=\binom{n-1}{\delta}\ne0,
\]
so their common root, if it exists, is algebraic and nonzero.

## 4. The precise missing lemma

The following would finish the exactly-two-interior-label case:

> **Candidate coprimality lemma.** For every \(n\ge3\), every \(2\le\delta\le n-1\), and every \(T\subseteq\{2,\ldots,\delta\}\), form the integers \(u_j\) by (2). Then
> \[
> \gcd_{\mathbb Q[Z]}(A_{n,\delta,T},B_{n,\delta,T})=1.
> \tag{10}
> \]

If (10) holds, (9) is impossible, so every nontrivial characteristic-zero Casas–Alvero polynomial has at least three distinct interior root labels. This still would not settle the unrestricted conjecture: it would only remove the exactly-two-interior-label stratum, leaving configurations with three or more interior labels and a moving witness assignment.

No proof of (10) is currently known. It is recorded as a target, not used as an established lemma.

## 5. Exact hostile tests

The accompanying script performs exact arithmetic over \(\mathbb Q\), not floating-point root approximations.

- It checks all \(T\) for every \(3\le n\le15\) and \(2\le\delta<n\): **32,738** exact gcd computations, all of degree zero.
- Independently of the closed formulas (7)–(8), it reconstructs every coefficient \(b_m(Z)\) from the original triangular recurrence and verifies both polynomial identities \(f(0)=(-1)^{n+\delta}A(Z)\) and \(f(Z)=(Z-1)^{n-\delta}B(Z)\) for all **494** cases with \(3\le n\le9\).
- It also checks **1,488** deterministic additional masks for \(16\le n\le50\). These are supplementary samples, not an exhaustive search in those degrees.

All gcds are computed exactly in the rational polynomial ring. The finite data support (10) but do not prove it.

Run:
\[
\texttt{python3 research/casas-alvero/exactly\_two\_interior\_root\_reduction.py}
\]
with SymPy 1.14.0.

## 6. What would be needed next

The key remaining mathematics is to prove (10), or find an exact triple \((n,\delta,T)\) for which the gcd is nonconstant. A useful first target is a structural description of the integer sequence \(u_j\): for \(m\in T\), its recurrence is the vanishing of the binomial transform \(\sum_j\binom mj u_j\). The leading coefficient of \(B\) is
\[
\sum_{j=0}^{\delta}\binom nj u_j
=(-1)^{|T|}\beta_n(T)\ne0,
\]
where \(\beta_n(T)\) is the descent-set count already derived in RESEARCH.md. This certifies that \(B\) really has degree \(\delta\), but it does not establish coprimality with \(A\).

The Lean files currently in the repository formalize other algebraic and tensor reductions. I have not added an uncompiled Lean theorem or hidden the missing coprimality step behind an axiom: the finite gcd calculations are exact computer algebra, not a kernel proof of (10).

## 7. Independent symbolic all-degree check for deficiency four

The shared research branch independently added a symbolic resultant proof for the two-interior/boundary-maximum case at \(\delta=4\). I checked its six nonempty witness patterns against the recurrence (2), then recomputed the same subcase from the new \(A_{n,\delta,T},B_{n,\delta,T}\) pair. The latter also covers the empty and full witness masks, so the check is for all eight \(T\subseteq\{2,3,4\}\).

Set \(n=M+4\) and \(t=M-2\), with \(M\ge2\).

- For \(T=\varnothing\), \(A(Z)=M(M+1)(M+2)(M+3)/24\), a nonzero constant.
- For \(T=\{2\},\{3\},\{2,3\},\{4\},\{3,4\},\{2,3,4\}\), the numerator of \(\operatorname{Res}_Z(A,B)\), after substituting \(M=t+2\), has all coefficients strictly of one sign. It cannot vanish for \(t\ge0\).
- The exceptional \(T=\{2,4\}\) has, up to the positive factor
  \[
  (t+2)^4(t+3)^4(t+4)^4(t+5)^4(t+7),
  \]
  the polynomial
  \[
  \begin{aligned}
  H(t)={}&5t^{11}+205t^{10}+3579t^9+34655t^8
  +202270t^7+717222t^6\\
  &+1431954t^5+1075050t^4-1334691t^3\\
  &-3336579t^2-2182221t-314361.
  \end{aligned}
  \]
  Its exact Sturm variations at \(0,1,2,+\infty\) are \(3,3,2,2\). Thus it has no root in \([0,1]\) or \([2,\infty)\), and exactly one root in \((1,2)\). Since \(t=M-2\) is a nonnegative integer, this factor cannot vanish at an admissible \(M\).

The script exactly_two_interior_root_reduction.py now reproduces this symbolic calculation using the same formulas (7)–(8), exact resultants over \(\mathbb Q(M)\), coefficient-sign checks and an exact Sturm chain. This is an all-degree exclusion for the \(\delta=4\) specialization of the candidate lemma, not merely a finite search. It is not Lean-formalized; the arithmetic is reproducible exact SymPy algebra.

The shared research branch independently excludes \(\delta=2,3\), and its symbolic \(\delta=4,5,6\) calculations are consistent with the resultants computed here. More strongly, the present \(A,B\) computation directly verifies the candidate coprimality condition for **all** witness masks at each \(\delta=4,5,6\), not only the masks remaining after the two-endpoint restriction. The first unresolved deficiency in this exactly-two-interior-label stratum is now \(\delta\ge8\). The universal coprimality lemma (10) remains unproved in general.



## 8. Independent symbolic all-degree checks for deficiencies five and six

I extended the same resultant computation in (7)–(8), independently of the shared branch's antiderivative-based \(P_M,Q_M\) presentation.

For each \(\delta\in\{5,6\}\), set \(n=M+\delta\), \(t=M-2\), and enumerate **every** \(T\subseteq\{2,\ldots,\delta\}\). Thus the audit includes masks which the two-endpoint restriction would already discard. For each mask, compute
\[
\operatorname{Res}_Z(A_{M+\delta,\delta,T}(Z),
                    B_{M+\delta,\delta,T}(Z))
\]
exactly in \(\mathbb Q(M)\), clear its constant rational denominator, and substitute \(M=t+2\).

For \(\delta=5\), all 16 masks are covered. Fifteen shifted resultant numerators have coefficients strictly all positive or strictly all negative. The sole mixed-sign mask is the binary mask 10, i.e. \(T=\{3,5\}\). Its exact Sturm variations at \(t=0,1,2,3,4,+\infty\) are
\[
(8,7,7,7,7,7).
\]
The root counts in \((0,1),(1,2),(2,3),(3,4),(4,+\infty)\) are respectively
\[
(1,0,0,0,0).
\]
So its only nonnegative real zero lies strictly between 0 and 1 and cannot equal \(t=M-2\).

For \(\delta=6\), all 32 masks are covered. Thirty-one shifted numerators have coefficients strictly all of one sign. The sole mixed-sign mask is 20, i.e. \(T=\{4,6\}\). Its exact Sturm variations at \(t=0,1,2,3,4,+\infty\) are
\[
(12,11,11,10,10,10).
\]
The root counts in the same five intervals are
\[
(1,0,1,0,0).
\]
Thus its only nonnegative real zeros lie strictly in \((0,1)\) and \((2,3)\), neither of which contains an integer. In both exceptional cases the endpoint evaluations at \(t=0,1,2,3,4\) are nonzero.

Together with the \(\delta=4\) audit, this gives an all-\(M\) exact resultant exclusion for every witness set at \(\delta=4,5,6\). The script computes the resultants in the \(A,B\) normalization itself, so this is a direct cross-check of the reduction rather than a transcription of the other agent's resultant polynomials. The calculations use SymPy's exact rational-function and Sturm algorithms, with no floating-point root estimates.

The shared research branch also records a second witness-word normalization in two_interior_witness_word_obstruction.md: it places the boundary maximum at \(0\), the centroid at \(1\), and the other interior label at \(T\). Its companion census checks 77,786 cases for \(2\le\delta\le12,\ 2\le M\le20\), with additional exact sweeps at \(\delta=13,14,15\). The Lean file TwoInteriorWitnessWord.lean proves the triangular recurrence and the normalized first coefficient \(b_1=-1\), with no sorry or added axioms; it does not prove the gcd lemma. This is a complementary exact audit in the reflected affine coordinate system, not a substitute for the missing all-\(\delta\) argument.

This remains a **finite list of deficiency values**, not a proof of the candidate lemma for arbitrary \(\delta\). The exactly-two-interior-label case with \(\delta\ge8\), and all cases with three or more interior labels, remain open.

**Unrestricted status:** OPEN. This branch contains a new general reduction and exact all-\(M\) resultant exclusions through deficiency seven; it does not exclude the two-interior case for all deficiencies and does not give a full Casas–Alvero proof or counterexample.

## 9. Independent symbolic all-degree check for deficiency seven

The same \(A,B\) resultant calculation has now been carried out for every witness set \(T\subseteq\{2,\ldots,7\}\), hence all 64 masks, with \(n=M+7\) and \(t=M-2\).

For 60 masks, the shifted resultant numerator has every coefficient strictly positive or every coefficient strictly negative, so it cannot vanish for \(t\ge0\). Four masks have mixed signs:
\[
\begin{array}{c|c|c|c}
\text{mask}&T&K&\text{sign of coefficients of }R(t+K)\\ \hline
23&\{2,3,4,6\}&5&+\\
27&\{2,3,5,6\}&1&-\\
40&\{5,7\}&1&+\\
42&\{3,5,7\}&3&+
\end{array}
\]
Here \(R(t)\) is the corresponding shifted resultant numerator. In each row, all coefficients of the translated polynomial \(R(x+K)\) have the indicated strict sign. For \(x\ge0\), it therefore cannot vanish. The only nonnegative integers not covered by that translated half-line are \(t=0,\ldots,K-1\); direct exact evaluation gives nonzero values (with signs respectively \(+,-,-,-,-\) for mask 23 at \(0,\ldots,4\); \(-\) for mask 27 at \(0\); \(-\) for mask 40 at \(0\); and \(-,-,-\) for mask 42 at \(0,1,2\)).

This proves that every one of the 64 resultant numerators is nonzero for every integer \(t=M-2\ge0\). Hence the two-interior-label/boundary-maximum stratum is excluded at deficiency \(\delta=7\), uniformly in \(M\).

The verifier implements the translated-coefficient argument exactly using integer binomial expansion, and checks every exceptional small integer with exact integer evaluation. No numerical root approximation or floating-point computation is used. The complete exact script now checks all masks through \(\delta=7\) symbolically.

Combining the all-degree cases already in the shared branch for \(\delta=2,3,4,5,6\) with this independent \(A,B\)-coordinate computation, the first unresolved deficiency in the exactly-two-interior-label stratum is \(\delta\ge8\). This does not constrain the case of three or more interior labels, so it does not address the unrestricted growing-root-count gap by itself.

