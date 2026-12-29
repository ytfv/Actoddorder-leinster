# Marked p-adic cluster quotient is a smaller Hasse–Casas–Alvero polynomial

**Status: proved reduction, conditional only on the p-adic cluster-depth theorem in this folder.** This records the witness information retained by the unit-scale residue quotient. It is a necessary condition on a hypothetical characteristic-zero counterexample, not a proof of the conjecture.

## Theorem

Let \(f\in K[X]\) be a hypothetical nontrivial monic characteristic-zero Casas–Alvero polynomial of degree \(n\), with distinct roots \(a_i\), multiplicities \(m_i\), maximum multiplicity \(M\), and deficiency \(\delta=n-M\). Choose, for each \(k=1,\ldots,\delta\), one witness label \(\sigma(k)\) such that
\[
f^{[n-k]}(a_{\sigma(k)})=0,
\]
where \(f^{[d]}=f^{(d)}/d!\) is the Hasse derivative (over characteristic zero this has the same zero set as the ordinary derivative).

Fix a prime power \(q=p^a\parallel n\), and write \(n=qm\). After the p-adic normalization and residue reduction described below, the distinct residue classes of the roots form blocks \(C\), each of total multiplicity
\[
W_C=\sum_{i\in C}m_i
\]
divisible by \(q\). There is a monic polynomial
\[
H(X)=\prod_C(X-\bar a_C)^{W_C/q}\in\kappa[X]
\]
over the residue field \(\kappa\) of characteristic \(p\), with the following properties:

1. \(\bar f=H^q\), \(\deg H=m=n/q\), and \(H\) has at least two distinct roots.
2. If \(\widetilde M=\max_C(W_C/q)\) and \(\widetilde\delta=m-\widetilde M\), then
   \[
   1\le\widetilde\delta\le\left\lfloor\frac{\delta}{q}\right\rfloor.
   \]
3. For every \(\ell=1,\ldots,\widetilde\delta\), the residue class
   \[
   \tau_p(\ell):=C\bigl(\sigma(q\ell)\bigr)
   \]
   is a marked common root of \(H\) and its Hasse derivative \(H^{[m-\ell]}\):
   \[
   H^{[m-\ell]}(\bar a_{\tau_p(\ell)})=0.
   \]
   Consequently \(H\) is a nontrivial Hasse–Casas–Alvero polynomial in characteristic \(p\).

The map \(\tau_p\) is the retained *marked witness assignment* on the quotient; it is not merely an unmarked statement that each derivative has some common root.

## Proof

Algebraize the finite root/witness incidence data and embed the resulting number field in a finite extension of \(\mathbb Q_p\). Translate and scale so that all roots are integral and their maximum pairwise p-adic distance is \(1\). This normalization is possible because the root set is finite and has at least two distinct points.

Let \(v\) be the normalized valuation. The p-adic cluster-depth theorem in padic_cluster_depths.md says that, for every positive rational depth \(t<\lambda_a\), every depth-\(t\) root cluster has total multiplicity divisible by \(p^a=q\). Choose \(t>0\) smaller than \(\lambda_a\) and smaller than every positive value among the finitely many valuations \(v(a_i-a_j)\). Then the depth-\(t\) clusters are exactly the residue classes: two roots lie in the same block precisely when their residues agree. Thus every residue block \(C\) has \(q\mid W_C\).

Since the roots are integral and \(f\) is monic,
\[
\bar f(X)=\prod_C(X-\bar a_C)^{W_C}
         =\left(\prod_C(X-\bar a_C)^{W_C/q}\right)^q
         =H(X)^q.
\]
The maximum root diameter is \(1\), so some pair of roots has valuation \(0\) and hence distinct residues. Therefore \(H\) has at least two distinct roots.

A residue block containing a root of multiplicity \(M\) has weight at least \(M\). Consequently
\[
\widetilde M\ge \frac Mq,\qquad
\widetilde\delta=\frac nq-\widetilde M
\le\frac{n-M}{q}=\frac{\delta}{q}.
\]
The integer \(\widetilde\delta\) is positive because \(H\) has at least two distinct roots. This proves item 2.

Now fix \(1\le\ell\le\widetilde\delta\). Since \(q\ell\le\delta\), the original zero-cover hypothesis supplies the chosen witness \(a_{\sigma(q\ell)}\) for derivative order
\[
n-q\ell=q(m-\ell).
\]
Hasse differentiation commutes with reduction. Also, in characteristic \(p\), the Frobenius identity
\[
(H(X+T))^q
=\left(\sum_{j\ge0}H^{[j]}(X)T^j\right)^q
=\sum_{j\ge0}\bigl(H^{[j]}(X)\bigr)^qT^{qj}
\]
shows that
\[
(H^q)^{[q(m-\ell)]}=\bigl(H^{[m-\ell]}\bigr)^q.
\]
Reducing the exact witness equation therefore gives
\[
0=\bar f^{[q(m-\ell)]}(\bar a_{\sigma(q\ell)})
 =\bigl(H^{[m-\ell]}(\bar a_{\tau_p(\ell)})\bigr)^q.
\]
The residue field is a field, so the expression inside the \(q\)-th power is zero. By construction \(\bar a_{\tau_p(\ell)}\) is also a root of \(H\). This proves item 3 for all \(\ell\le\widetilde\delta\).

These are exactly the nonautomatic Hasse-derivative orders \(m-\ell\) from \(\widetilde M\) through \(m-1\). The remaining positive orders \(d<\widetilde M\) vanish at a root of multiplicity \(\widetilde M\) automatically. Hence \(H\) is Hasse–Casas–Alvero. \(\square\)

## What this adds to the p-adic lower bound

Since \(H\) has at least two roots, \(\widetilde\delta\ge1\). Item 2 immediately gives
\[
\delta\ge q=p^{v_p(n)},
\]
the established prime-power lower bound. More information is retained than in that inequality: for each quotient derivative \(H^{[m-\ell]}\), the actual original witness label for index \(q\ell\) determines its residue-cluster witness \(\tau_p(\ell)\).

For different primes dividing \(n\), this construction gives different quotient polynomials and different marked maps, all induced from the *same* original assignment \(\sigma(k)\). Their compatibility is a concrete cross-prime constraint. It should be imposed on the original labels before passing to residue classes; distinct original labels may merge in one prime's partition and remain separate in another.

## Why this still does not close the gap

The quotient \(H\) need not be a pure power or a trivial Hasse–CA polynomial in characteristic \(p\). The exact modular model
\[
X(X-1)^2(X-2)\in\mathbb F_5[X]
\]
recorded in all_root_pairwise_witness_load.md is already a nontrivial degree-four Hasse–Casas–Alvero polynomial. Thus the existence of \(H\), even together with \(p> \deg H\), is not itself contradictory.

Nor can the characteristic-zero pairwise Pascal inequality simply be applied to \(H\): its proof uses positive Pascal minors over characteristic zero, and one such minor is \(5\), which vanishes in the displayed \(\mathbb F_5\) model.

The unresolved target is now sharply phrased: use the fact that the marked maps \(\tau_p\) for the different prime powers all come from one characteristic-zero witness assignment, together with the *lift-level* equations, to rule out simultaneous nontrivial quotient models. Separate residue-cluster feasibility or an unmarked characteristic-\(p\) CA classification is insufficient.

No unrestricted characteristic-zero proof or counterexample is claimed.
