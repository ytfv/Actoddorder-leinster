# Attack 16 — exclude three nonzero witness roots for one five-term support

**Proposition.** A degree-20 Casas–Alvero polynomial in centroid normal form cannot have gap-support
\[
S=\{2,3,4,5,19\}
\]
and have its five active Hasse derivative conditions witnessed by exactly three distinct nonzero roots.

This is a support-specific exact characteristic-zero exclusion. It does not establish the three-witness-root case for all five-term supports.

## 1. Scenario and coefficient recurrence

The active Hasse derivative orders for this support are
\[
18,\ 17,\ 16,\ 15,\ 1.
\]
The centroid is the simple root \(0\). For each active order choose one nonzero common root of the polynomial and that Hasse derivative. Suppose the selected witnesses comprise exactly three distinct values \(\theta_1,\theta_2,\theta_3\).

Relabel the three values so that the witness for the first active derivative (order 18) is \(\theta_1\). Since the Casas–Alvero equations are homogeneous under scaling, normalize \(\theta_1=1\) and write
\[
\theta_2=y,\qquad\theta_3=z.
\]
The other four active derivative witnesses can each be assigned to one of these three values. Surjectivity requires that both \(y\) and \(z\) occur. There are exactly
\[
3^4-2\cdot2^4+1=50
\]
such labelled assignments after fixing the first witness to \(\theta_1\). Interchanging the labels \(y,z\) merely duplicates symmetric cases; retaining both is harmless and makes the census transparent.

For a fixed assignment \(\sigma\), the triangular recurrence from Marashdeh's Theorem 4.1 gives
\[
a_{m_k}
=-\sum_{i<k}\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_{\sigma(k)}^{m_k-m_i},
\qquad a_0=1,\quad m_0=0.
\]
Thus all five non-leading coefficients are explicit polynomials in \(\mathbb Z[y,z]\). <https://arxiv.org/abs/2608.14726>

## 2. Eliminate one ratio variable

Let \(G_1=P(1)\), \(G_2=P(y)/y\), and \(G_3=P(z)/z\). Division by \(y,z\) is legitimate because an active derivative with nonzero coefficient cannot have \(0\) as a witness. If the three witness roots are common roots of \(P\), then
\[
G_1(y,z)=G_2(y,z)=G_3(y,z)=0.
\]

Treat these as polynomials in \(y\) over \(\mathbb Q[z]\), and form
\[
R_2(z)=\operatorname{Res}_y(G_1,G_2),\qquad
R_3(z)=\operatorname{Res}_y(G_1,G_3).
\]
Any common solution of the three equations would give a common zero of \(R_2\) and \(R_3\). Therefore it is enough to prove
\[
\gcd_{\mathbb Q[z]}(R_2,R_3)=1.
\]

The checker computes both resultants exactly over \(\mathbb Q\), then computes their exact polynomial gcd. There is no modular reduction, interpolation, numerical approximation, or prime-selection step.

## 3. Complete assignment census

All 50 surjective assignments have been checked. In every case, the two resultants are nonzero and their gcd has degree zero. The maximum degree of either resultant in the audit is 361. The JSON audit records, for each assignment, both resultant degrees, the constant gcd, and SHA-256 fingerprints of the full exact resultant coefficient lists.

Reproduce from the repository root:
~~~sh
python -m unittest discover -s Leinster/CasasAlvero -p "test_support_2_3_4_5_19_three_root.py" -v
python Leinster/CasasAlvero/support_2_3_4_5_19_three_root.py --output artifacts/support-2-3-4-5-19-three-root.json
~~~

## 4. Boundary

This excludes exactly three distinct nonzero witness roots for the single gap-support \(\{2,3,4,5,19\}\). It does not exclude the three-root scenario for other supports, does not exclude four or more distinct nonzero witness roots, and does not solve degree 20 or the unrestricted conjecture. The exact resultant calculation is computer-assisted and has not been formalized in Lean.
