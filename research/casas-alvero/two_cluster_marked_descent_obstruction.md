# Near-critical p-adic two-cluster and marked-descent obstruction

**Status (29 December 2026).** A root-count-independent necessary condition in the range
\(p^a\leq\delta<2p^a\). This is not a proof of the Casas–Alvero conjecture. It couples the cluster theorem to the *marked* witness recurrence, and it also identifies exactly why the first binary descent-number congruence does not yet give the required contradiction.

Write \(q=p^a\), where \(p^a\parallel n\), and \(m=n/q\), so \(p\nmid m\). Let \(M=n-\delta\) be the largest root multiplicity.

## Theorem

Suppose a nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\) exists and
\[
q\leq\delta<2q.
\]
Then:

1. In a normalized algebraic \(p\)-adic splitting field, at every sufficiently close positive cluster scale \(t<\lambda_a\), the roots form exactly two clusters, of total multiplicities \(n-q\) and \(q\).
2. After an affine normalization taking these two residue classes to \(0\) and \(1\), the residual polynomial is
   \[
   \bar f(X)=X^{n-q}(X-1)^q.
   \]
3. The marked witness \(w_q\) for the Hasse derivative of order \(n-q\) belongs to the residue class \(1\), and
   \[
   m+(-1)^q\equiv0\pmod p.
   \]
   In particular, if \(p\) is odd then \(m\equiv1\pmod p\). Thus, for odd \(p\) with \(m\not\equiv1\pmod p\), every counterexample must satisfy
   \[
   \boxed{\delta\geq2p^a.}
   \]
4. Let \(b_0=1,b_1,\ldots,b_n\) be the binomial-normalized Taylor coefficients at the root in the larger cluster:
   \[
   f(X)=\sum_{j=0}^n\binom nj b_jX^{n-j},\qquad b_j=0\quad(j>\delta).
   \]
   For each \(1\leq j<n\), choose a root witness \(w_j\) of the normalized degree-\(j\) Hasse derivative, taking \(w_j=0\) whenever \(b_j=0\). Let \(T\subseteq\{1,\ldots,\delta\}\) be the set of indices whose chosen witnesses reduce to \(1\). Then
   \[
   q\in T
   \quad\text{and}\quad
   v_p\bigl(\beta_n(T)\bigr)
   \geq
   \min_{1\leq\ell\leq n}
   \left(v_p\binom n\ell+\ell\lambda_a\right)>0,
   \tag{*}
   \]
   where \(\beta_n(T)\) is the number of permutations of \(n\) with descent set exactly \(T\), and
   \[
   \lambda_a=\frac{1}{n-p^{a-1}}.
   \]
   In particular, \(p\mid\beta_n(T)\).

The theorem is uniform in the number of distinct roots.

## Proof

Use the p-adic cluster result in [padic_cluster_depths.md](padic_cluster_depths.md). Normalize the root diameter to one and all roots to be integral. For any rational \(t\) with \(0<t<\lambda_a\), each cluster in the ultrametric partition at depth \(t\) has total multiplicity divisible by \(q\). The definition of \(\lambda_a\) in that note gives
\[
\lambda_a=\min_{1\leq j<n,\ q\nmid j}
\frac{a-v_p(j)}{n-j}
=\frac1{n-p^{a-1}}.
\]
Indeed, the minimum is attained at \(j=p^{a-1}\); indices with smaller p-adic valuation give a no-smaller ratio.

Let \(C_0\) be the cluster containing a root of multiplicity \(M=n-\delta\). Since \(\delta<2q\), its mass is greater than \(n-2q\). There is at least one other cluster, because the normalized root diameter is one and \(t>0\). Every cluster mass is a positive multiple of \(q\), so the mass of \(C_0\) is at most \(n-q\). The only multiple of \(q\) strictly between \(n-2q\) and \(n\) that can occur is therefore \(n-q\). The complement has total mass exactly \(q\), and must itself be one cluster. This proves the two-cluster assertion.

Within either cluster all root differences have positive valuation; every cross-cluster difference has valuation zero (otherwise the normalized diameter would be less than one). Translate a root in \(C_0\) to zero and scale a root in the other cluster to one. Reduction of the monic factorization gives
\[
\bar f(X)=X^{n-q}(X-1)^q.
\]

In characteristic \(p\), all intermediate binomial coefficients \(\binom qi\), \(0<i<q\), vanish. Expanding \(\bar f\) and taking the Hasse derivative of order \(n-q\) gives the exact identity
\[
H_{n-q}\bar f(X)=(-1)^q+\binom nq X^q
=(-1)^q+mX^q,
\]
where the last equality is Lucas' congruence. A common witness for this derivative must reduce to a root of \(\bar f\), hence to either zero or one. The displayed derivative is nonzero at zero. It must therefore vanish at one, which forces
\[
m+(-1)^q=0\quad\text{in }\mathbb F_p,
\]
and forces the marked witness \(w_q\) to reduce to one. This proves assertions 2 and 3.

For assertion 4, the normalized Hasse identity for the witness at index \(j\) is
\[
b_j=-\sum_{i<j}\binom ji b_iw_j^{j-i}.
\tag{1}
\]
If \(b_j=0\), choosing \(w_j=0\) is valid. If \(j>\delta\), the coefficient \(b_j\) is zero and the same choice is made. Thus all chosen witnesses are integral and lie in one of the two clusters. Put \(v_j=0\) or \(1\) according to their residue class, and set \(T=\{j:v_j=1\}\). We have \(w_j-v_j\) of valuation at least \(t\) for every \(j\), and the derivative calculation above gives \(q\in T\).

Replace the witnesses \(w_j\) in (1) by the binary values \(v_j\), and let \(\widetilde b_j\) be the resulting triangular recurrence. The exact descent-set identity recorded in [RESEARCH.md](RESEARCH.md) (and derived there by inclusion–exclusion) says
\[
\widetilde f(1)
:=\sum_{j=0}^n\binom nj\widetilde b_j
=(-1)^{|T|}\beta_n(T).
\]
The original normalized polynomial has the chosen root at one, so \(f(1)=0\). The multinomial perturbation estimate in [witness_multinomial_perturbation.md](witness_multinomial_perturbation.md), applied to (1), gives
\[
v_p\bigl(f(1)-\widetilde f(1)\bigr)
\geq
\min_{1\leq\ell\leq n}
\left(v_p\binom n\ell+\ell t\right).
\]
Letting \(t\) increase to \(\lambda_a\) proves (*). The minimum is strictly positive because \(\lambda_a>0\), hence the integer \(\beta_n(T)\) is divisible by \(p\). This completes the proof.

## Why this does not yet close the gap

The lower bound in (*) does not in general reach \(a\). At \(\ell=q\),
\[
v_p\binom nq=0,\qquad
q\lambda_a=\frac{1}{m-1/p}<1
\quad(m\geq2).
\]
So the uniform perturbation estimate by itself yields only one factor of \(p\), not \(p^a\).

This failure is real for the *coarse binary data*, not a rounding issue. Take
\[
n=24,\quad p=2,\quad q=8,\quad m=3,\quad T=\{8\}.
\]
Then \(q\in T\), the forced congruence \(m\equiv1\pmod2\) holds, and
\[
\beta_{24}(\{8\})=\binom{24}{8}-1=735470,
\qquad v_2(735470)=1,
\]
whereas \(a=3\). This is **not** a Casas–Alvero counterexample and is not asserted to be liftable to one. It is an exact obstruction to the proposed intermediate step “two clusters plus the order-\(n-q\) marked witness force \(p^a\mid\beta_n(T)\)”. Any continuation must use the other marked derivative equations, higher cluster levels, or a sharper suffix-sensitive perturbation estimate; the first binary descent congruence cannot do the job alone.

The general tensor observability bound in [effective_deficiency_bound.md](effective_deficiency_bound.md) still grows rapidly with the number of interior roots. Nothing above supplies the missing uniform upper bound on \(\delta\), and no unrestricted proof is claimed.

## Next exact target

In the special case \(n=3\cdot2^a\), combine the forced marker \(q\in T\) with the audited mod-4/mod-8 marker relations in [marked_dyadic_mod8_lift.md](marked_dyadic_mod8_lift.md), retaining the actual witness indices rather than only their binary residue classes. For general \(p^a\parallel n\), formulate the analogous recursive marked-cluster tree and prove that the full witness word cannot realize the required suffix-sensitive divisibility. The remaining issue is precisely this simultaneous marked-witness compatibility; it is not a root-count enumeration problem.
