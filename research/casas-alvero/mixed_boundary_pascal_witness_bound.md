# Mixed interior–boundary Pascal bound and witness-mass transfer

**Status:** unconditional all-degree polynomial interpolation lemma and a new Casas–Alvero witness-allocation consequence. This is a genuine necessary condition, not an exclusion of the unrestricted conjecture. The exact Pascal minor is audited through degree 12, and the two-label arithmetic corollary is formalized in Lean without any sorry or added axioms.

## 1. Mixed Pascal lemma

Let \(f\in\mathbb C[X]\) have degree \(n\), and let \(M\) be its maximum root multiplicity. Let \(a\ne b\) be roots of multiplicities \(u,v\), respectively. For a set
\[
S\subseteq\{M,M+1,\ldots,n-1\},
\]
suppose
\[
f^{(q)}(a)=0\qquad(q\in S).
\]
Then
\[
\boxed{u+v+|S|\le n.}\tag{1}
\]

The point is that **\(b\) need not be an interior root**. It may be a boundary root of multiplicity \(M\). The known two-interior-label inequality counts witness orders assigned to both interior labels; (1) gives a one-label cap against any second root.

### Proof

Apply an affine change of variable so that \(a=0\), \(b=1\), and make \(f\) monic. Write
\[
f(X)=\sum_{j=u}^{n}A_jX^j,\qquad A_n=1.
\]
The multiplicity \(u\) removes every exponent \(j<u\). For \(q\in S\), the derivative condition gives \(A_q=f^{(q)}(0)/q!=0\). Thus every possibly nonzero coefficient has exponent in
\[
C=\{u,\ldots,M-1\}
  \ \cup\ \bigl(\{M,\ldots,n-1\}\setminus S\bigr)
  \ \cup\ \{n\}.
\]
Put \(\delta=n-M\), \(s=\delta-|S|\), and
\[
N=|C|=(M-u)+s+1=n-u-|S|+1.
\]

Assume (1) fails. Then \(v\ge N\). Since \(1\) is a root of multiplicity \(v\),
\[
f^{(q)}(1)=0\qquad(0\le q<N).
\]
Divide the \(q\)-th equation by \(q!\). In the coefficient vector \((A_j)_{j\in C}\), these equations have matrix
\[
P_{q,j}=\binom jq,\qquad 0\le q<N,\quad j\in C.
\]

List the exponents increasingly as \(c_0<\cdots<c_{N-1}\). The first \(M-u\) columns are \(u,u+1,\ldots,M-1\), so \(c_i=u+i\ge i\) there. The remaining \(s+1\) columns are distinct members of \(\{M,\ldots,n\}\), so their \(\ell\)-th member is at least \(M+\ell\); the corresponding row index is \(M-u+\ell\le M+\ell\). Therefore \(i\le c_i\) for every \(i\).

The Pascal-minor lemma already proved in the repository's pairwise Pascal witness obstruction says that for strictly increasing nonnegative integer sequences \(r_i,c_i\) with \(r_i\le c_i\),
\[
\det\!\left[\binom{c_j}{r_i}\right]_{i,j=0}^{N-1}>0.
\]
Apply it with \(r_i=i\). The matrix \(P\) is invertible, so all \(A_j\) for \(j\in C\) vanish. All coefficients outside \(C\) were already zero, contradicting \(A_n=1\). This proves (1). \(\square\)

No real-rootedness or collinearity assumption is used.

## 2. Application to every CA polynomial

Let \(f\) be a nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with maximum multiplicity \(M\) and deficiency
\[
\delta=n-M.
\]
The convex-hull boundary-witness lemma on this branch says that every common-root witness for a derivative of order \(q\ge M\) is an interior root label. Choose one such witness for each \(q=M,\ldots,n-1\). For each interior label \(a_i\), let \(K_i\) be the set of these derivative orders assigned to \(a_i\). The \(K_i\) partition the \(\delta\) orders.

For any interior label \(a_i\) and **any other root** \(b\), the mixed Pascal lemma applies with \(S=K_i\):
\[
\boxed{m_i+m_b+|K_i|\le n.}\tag{2}
\]
Here \(m_i,m_b\) are the root multiplicities. In particular, if \(b\) is a maximum-multiplicity root distinct from \(a_i\), then
\[
\boxed{|K_i|\le \delta-m_i.}\tag{3}
\]
Equivalently, at least \(m_i\) of the top \(\delta\) derivative orders must be assigned to *other* interior labels:
\[
\sum_{j\ne i}|K_j|=\delta-|K_i|\ge m_i.\tag{4}
\]

This is the mixed interior–boundary strengthening: it does not require a second interior label as the comparison root. If \(a_i\) itself is a maximum-multiplicity root, use instead a root \(b\) of largest multiplicity among the other labels; (2) then gives
\[
|K_i|\le n-M-M_2,
\]
where \(M_2\) is the second-largest root multiplicity.

### Exactly two interior labels

The existing pairwise Pascal theorem shows that neither of two interior labels can have multiplicity \(M\), so a maximum root is a boundary label. Write the two interior roots as \(a,b\), with multiplicities \(u,v\). Their assignment sets partition all top derivative orders:
\[
|K_a|+|K_b|=\delta.
\]
Apply (3) to each:
\[
|K_a|\le\delta-u,\qquad |K_b|\le\delta-v.
\]
Consequently
\[
\boxed{|K_a|\ge v,\qquad |K_b|\ge u.}\tag{5}
\]
Thus the centroid/interior witness pattern cannot concentrate the top derivative orders at one of the two interior roots: each must witness at least as many top derivatives as the *other* root's multiplicity.

This sharpens the bookkeeping in the existing two-interior-label boundary-maximum reduction. It does not by itself exclude the two-interior-label case. In that note's notation, (5) restricts the binary assignment set \(T\) by
\[
u\le |T|\le\delta-v.
\]
The remaining obstruction is still the branch where \(h(1)=0\) (and more generally the simultaneous Hermite conditions after \(M\)-fold integration); no universal resultant or incompatibility has been proved.

## 3. Why this does not yet close the growing-root-count gap

For \(t\ge3\) interior labels, (4) says every interior label must have at least its multiplicity many top-order witnesses elsewhere. These are genuine cross-label constraints, but they remain compatible with a growing number of interior labels and with the near-squarefree profile \(M=2\). When all interior multiplicities are \(1\), (4) merely says each selected label must have at least one top derivative witnessed away from itself.

A tempting stronger statement would count the same missing Taylor coefficients against *two or more* comparison roots simultaneously. We do **not** use that claim. The repository's hostile examples for multipoint Pascal extensions show that naive multipoint row-counting can be singular even with distinct interior nodes and extra higher-derivative rows. The proof above deliberately uses one second root, where the Pascal minor is genuinely totally positive.

The next general step would be a multi-root Hermite/Pascal statement that incorporates the *specific complete consecutive family* of high derivative witnesses, and survives those hostile sparse examples. No such statement is established here. Alternatively, one needs to combine the caps (2) for the same marked labels at different primes; (2) alone does not identify the same label across places.

## 4. Sharpness and exact computation

The polynomial inequality (1) is sharp as a general polynomial statement. For \(1\le M<n\), take
\[
f(X)=X^n-X^M,\quad a=0,\quad b=1,\quad
S=\{M+1,\ldots,n-1\}.
\]
The root at \(0\) has multiplicity \(u=M\), the root at \(1\) is simple, and \(f^{(q)}(0)=0\) for every \(q\in S\). Hence
\[
u+v+|S|=M+1+(n-M-1)=n.
\]
This is not a CA counterexample; it verifies that the numerical bound cannot be improved without using further CA structure.

The accompanying exact Python audit independently enumerates every cutoff \(M\), multiplicities \(1\le u,v\le M\), and every subset \(S\subseteq\{M,\ldots,n-1\}\), through \(n=14\). Whenever \(u+v+|S|>n\), it constructs the exact square Pascal minor from the proof and computes its determinant by fraction-free Bareiss elimination. The run checks 194,062 incidence patterns; 16,143 violating patterns all have strictly positive integer determinants. It also checks 190 sharp examples \(X^n-X^M\) through degree 20. This finite audit checks indexing and determinant arithmetic; the LGV proof above is the all-degree argument.

The small arithmetic consequence (5) is formalized in MixedBoundaryPascal.lean. Its axiom audit is part of the file. That Lean file formalizes the natural-number allocation consequence only; it does not pretend to formalize the complex-polynomial Pascal determinant proof.
