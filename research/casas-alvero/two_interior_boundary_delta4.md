# Two interior root labels: exact exclusion at deficiency four

**Status.** This extends the shared branch's all-degree exactly-two-interior-label reduction from deficiencies \(\delta=2,3\) to \(\delta=4\). The new step is a symbolic resultant certificate over \(\mathbb Q(M)\), with an exact sign argument valid for every integer \(M\ge2\). This is not an unrestricted Casas–Alvero proof: the case of three or more interior labels remains open.

## 1. Geometric and witness reduction

Assume \(f\) is a nontrivial complex Casas–Alvero polynomial with exactly two distinct root labels in the relative interior of the convex hull of all root labels. Let \(M\) be the maximum root multiplicity and \(\delta=n-M\).

The shared branch's pairwise Pascal-minor theorem gives
\[
m_a+m_b\le M
\]
for the two interior multiplicities. In particular \(M\ge2\), neither interior label has multiplicity \(M\), and a maximum-multiplicity root \(A\) lies on the convex-hull boundary. The centroid \(c\), which is a root, is interior and hence is one of the two interior labels. Translate and scale so the centroid is \(0\), the other interior label is \(1\), and the boundary root is \(A\). Thus
\[
A\ne0,\qquad A\ne1,\qquad \operatorname{mult}_A(f)=M.
\]

The boundary-witness lemma forces every common-root witness for derivative orders \(M,\ldots,n-1\) to be one of \(0,1\). Put \(h=f^{(M)}\), and rescale \(f\) so that \(h\) is monic of degree \(\delta\). Since the centroid of \(f\) is \(0\), the centroid of \(h\) is also \(0\). For each \(m=1,\ldots,\delta\), choose a witness \(r_m\in\{0,1\}\) for \(h^{(\delta-m)}\). The top derivative \(h^{(\delta-1)}\) has unique root \(0\), so \(r_1=0\).

Write
\[
h(X)=\sum_{m=0}^{\delta}\binom{\delta}{m}b_mX^{\delta-m},
\qquad b_0=1,\quad b_1=0.
\]
The exact Taylor recurrence at \(r_m\) is
\[
b_m=-\sum_{j<m}\binom mj b_jr_m^{m-j}.
\]
With
\[
T=\{m\in\{2,\ldots,\delta\}:r_m=1\},
\]
this gives \(b_m=0\) for \(m\notin T\), while for \(m\in T\),
\[
b_m=z_m,\qquad
z_m=-\sum_{\substack{j\in\{0\}\cup T\\j<m}}\binom mjz_j,
\qquad z_0=1.
\]

We use the separate two-endpoint witness theorem in research/casas-alvero/two_endpoint_witness_obstruction.md: two distinct roots that are both different from the centroid cannot cover all derivative orders \(1,\ldots,n-2\). Here the pair is \(A,1\), both non-centroid. Since \(A\) already witnesses all orders below \(M\), the chosen witnesses at orders \(M,\ldots,n-2\) cannot all be \(1\). Equivalently,
\[
T\ne\{2,\ldots,\delta\}.
\tag{1}
\]

For \(\delta=4\), there are two cases.

- If \(h(0)=0\), we may choose \(r_4=0\), so \(T\subseteq\{2,3\}\). The case \(T=\varnothing\) gives \(h=X^4\). Integrating \(M\) times and using \(f(0)=0\) gives a polynomial with at most \(M\) nonzero monomials. Its nonzero root \(A\) would have multiplicity \(M\), contradicting the sparse-root multiplicity lemma (a nonzero root of an \(s\)-term polynomial has multiplicity at most \(s-1\)). Hence
  \[
  T\in\bigl\{\{2\},\{3\},\{2,3\}\bigr\}.
  \]
- If \(h(1)=0\), choose \(r_4=1\), so \(4\in T\). Condition (1) leaves
  \[
  T\in\bigl\{\{4\},\{2,4\},\{3,4\}\bigr\}.
  \]

The recurrence gives the following exact monic polynomials:
\[
\begin{array}{c|l}
T&h_T(X)\\ \hline
\{2\}&X^4-6X^2\\
\{3\}&X^4-4X\\
\{2,3\}&X^4-6X^2+8X\\
\{4\}&X^4-1\\
\{2,4\}&X^4-6X^2+5\\
\{3,4\}&X^4-4X+3
\end{array}
\tag{2}
\]

## 2. Two exact equations in the boundary root

Fix one of the six polynomials \(h=h_T\) in (2), and write \(h(X)=\sum_{r=0}^4h_rX^r\). Define
\[
R_{M+r,M}(X;A)
=
X^{M+r}-\sum_{q=0}^{M-1}
\binom{M+r}{q}A^{M+r-q}(X-A)^q.
\]
This is the Taylor remainder of \(X^{M+r}\) at \(A\) after degree \(M-1\); it has a zero of order at least \(M\) at \(A\), and
\[
\frac{d^M}{dX^M}R_{M+r,M}(X;A)
=\frac{(M+r)!}{r!}X^r.
\]
The unique polynomial with \(M\)-th derivative \(h\) and a zero of order \(M\) at \(A\) is therefore
\[
f(X)=\sum_{r=0}^4 h_r\frac{r!}{(M+r)!}R_{M+r,M}(X;A).
\tag{3}
\]
The original root conditions \(f(0)=f(1)=0\), using \(A\ne0,1\), reduce exactly to
\[
U_T(A)=0,\qquad V_T(A)=0,
\tag{4}
\]
where
\[
U_T(Y)=\sum_{r=0}^4\frac{h_r}{M+r}Y^r
\]
and
\[
V_T(Y)=
\sum_{r=0}^4h_r
\sum_{j=0}^r
\frac{\binom rj}{\binom{M+j}{j}}\,
Y^{r-j}(1-Y)^j.
\]
More precisely,
\[
f(0)=\frac{(-1)^M A^M}{(M-1)!}U_T(A),
\qquad
f(1)=\frac{(1-A)^M}{M!}V_T(A).
\]
Thus a candidate CA polynomial in this branch would force \(U_T,V_T\) to have a common complex root.

## 3. Exact resultants

Compute the resultant with respect to \(Y\) over the rational-function field \(\mathbb Q(M)\). For all six patterns the denominator is
\[
D(M)=(M+1)^4(M+2)^4(M+3)^4(M+4)^8,
\]
which is strictly positive for every integer \(M\ge2\).

The exact resultants are:
\[
\operatorname{Res}_Y(U_{\{2\}},V_{\{2\}})
=
\frac{-20736(M+5)^2P_2(M)}{D(M)},
\]
where
\[
P_2(M)=6M^8+72M^7+269M^6+186M^5
-609M^4-232M^3+1032M^2-400;
\]
\[
\operatorname{Res}_Y(U_{\{3\}},V_{\{3\}})
=
\frac{-6912(M^2+8M+18)P_3(M)}{D(M)},
\]
where
\[
P_3(M)=M^{10}+16M^9+96M^8+240M^7+69M^6
-696M^5-610M^4+1136M^3+1260M^2-216;
\]
\[
\operatorname{Res}_Y(U_{\{2,3\}},V_{\{2,3\}})
=
\frac{-6912(2M+9)P_{23}(M)}{D(M)},
\]
where
\[
\begin{aligned}
P_{23}(M)={}&4M^{11}+78M^{10}+626M^9+2617M^8
+5724M^7+4484M^6\\
&-6066M^5-13851M^4-3960M^3+4968M^2-432;
\end{aligned}
\]
\[
\operatorname{Res}_Y(U_{\{4\}},V_{\{4\}})
=
\frac{-256P_4(M)}{D(M)},
\]
where
\[
\begin{aligned}
P_4(M)={}&M^{12}+24M^{11}+254M^{10}+1564M^9
+6216M^8+16568M^7\\
&+29066M^6+29772M^5+9895M^4
-9784M^3-5256M^2+5920M-1296;
\end{aligned}
\]
\[
\operatorname{Res}_Y(U_{\{2,4\}},V_{\{2,4\}})
=
\frac{4096(M+5)P_{24}(M)}{D(M)},
\]
where
\[
\begin{aligned}
P_{24}(M)={}&5M^{11}+95M^{10}+579M^9+533M^8
-7234M^7-23406M^6\\
&+514M^5+80302M^4+60093M^3
-45185M^2-21125M+10125;
\end{aligned}
\]
and
\[
\operatorname{Res}_Y(U_{\{3,4\}},V_{\{3,4\}})
=
\frac{6912P_{34}(M)}{D(M)},
\]
where
\[
\begin{aligned}
P_{34}(M)={}&6M^{10}+124M^9+1059M^8+4736M^7
+11292M^6+11316M^5\\
&-5301M^4-18952M^3-5448M^2+7648M+3888.
\end{aligned}
\]

These expressions are exact polynomial resultants, not numerical approximations. Their specializations are valid for \(M\ge2\): the leading coefficients of \(U_T,V_T\), as polynomials in \(Y\), are respectively
\[
\frac{1}{M+4},\qquad \frac{M}{M+4},
\]
so both retain degree four, and all displayed denominators are nonzero.

## 4. The resultants never vanish at an integer \(M\ge2\)

Put \(u=M-2\), so \(u\) is a nonnegative integer.

For \(T=\{2\},\{3\},\{2,3\},\{4\},\{3,4\}\), direct expansion of the displayed numerators after substituting \(M=u+2\) shows that every coefficient is strictly of one sign (negative for the first four cases, positive for \(\{3,4\}\)). Thus none of these five numerators vanishes for \(u\ge0\).

For the remaining pattern \(T=\{2,4\}\), the coefficient signs of \(P_{24}(u+2)\), in descending order, have exactly one sign change:
\[
+,+,+,+,+,+,+,+,+,-,-,-,-.
\]
Also, exact evaluation gives
\[
P_{24}(3)=-3\,702\,912<0,\qquad
P_{24}(4)=117\,037\,737>0.
\]
By the intermediate value theorem there is a positive root of \(P_{24}(u+2)\) with \(1<u<2\). By Descartes' rule of signs there is at most one positive root, counted with multiplicity. Hence this is its unique positive root. In particular, it has no zero at any nonnegative integer \(u\). Therefore \(P_{24}(M)\ne0\) for every integer \(M\ge2\).

It follows that all six resultants in Section 3 are nonzero for every integer \(M\ge2\). Consequently \(U_T,V_T\) have no common complex root in any of the six allowed witness patterns. This contradicts (4).

## 5. Consequence and remaining cases

Combining the shared branch's analytic exclusions for \(\delta=2,3\) in research/casas-alvero/two_interior_labels_boundary_max_reduction.md with the exact \(\delta=4\) elimination above gives:

> **Theorem.** A nontrivial characteristic-zero Casas–Alvero polynomial with exactly two distinct interior root labels must have multiplicity deficiency
> \[
> \delta=n-M\ge5.
> \]

The boundary maximum is automatic in the exactly-two-interior-label case by \(m_a+m_b\le M\), as recorded in the latest shared-branch update.

This does **not** exclude the case of exactly two interior labels with \(\delta\ge5\), or the case of three or more interior labels. It does not bound the number of distinct roots uniformly, and it does not close the unrestricted conjecture. The general tensor bound still grows with the number of distinct roots; the p-adic witness-skeleton height estimate still lacks a sufficiently strong upper bound.

## Reproduction

Run:
    python3 research/casas-alvero/two_interior_boundary_delta4_certificate.py

The script reconstructs all six \(h_T\) from the triangular witness recurrence, computes the six resultants exactly in \(\mathbb Q(M)[Y]\), verifies the common denominator and leading coefficients, checks the coefficient-sign and Descartes certificates, and performs direct exact gcd regressions for \(M=2,\ldots,14\). The finite gcd regression is supplementary; the universal conclusion follows from the symbolic resultant formulas and the sign analysis above.
