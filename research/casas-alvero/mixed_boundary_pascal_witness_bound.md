# Two-root Pascal witness cap and the mixed interior–boundary CA application

**Status:** unconditional all-degree polynomial interpolation lemma and a new Casas–Alvero witness-allocation consequence. This is a genuine necessary condition, not an exclusion of the unrestricted conjecture. The exact Pascal-minor audit is reproducible through degree 14, and the arithmetic consequences are formalized in Lean without sorry or added axioms.

## 1. Two-root Pascal lemma

Let \(f\in\mathbb C[X]\) have degree \(n\), and let \(a\ne b\) be roots of multiplicities \(u,v\), respectively. Let
\[
S\subseteq\{u,u+1,\ldots,n-1\}
\]
and suppose
\[
f^{(q)}(a)=0\qquad(q\in S).
\]
Then
\[
\boxed{u+v+|S|\le n.}\tag{1}
\]

No maximum-multiplicity parameter, real-rootedness, collinearity, or Casas–Alvero hypothesis is required.

### Proof

Apply an affine change of variable so that \(a=0\), \(b=1\), and make \(f\) monic. Write
\[
f(X)=\sum_{j=u}^{n}A_jX^j,\qquad A_n=1.
\]
The multiplicity \(u\) removes every exponent \(j<u\). For \(q\in S\), the derivative condition gives \(A_q=f^{(q)}(0)/q!=0\). Thus every possibly nonzero coefficient has exponent in
\[
C=\bigl(\{u,\ldots,n-1\}\setminus S\bigr)\cup\{n\}.
\]
Put
\[
N=|C|=n-u-|S|+1.
\]

Assume (1) fails. Then \(v\ge N\). Since \(1\) is a root of multiplicity \(v\),
\[
f^{(q)}(1)=0\qquad(0\le q<N).
\]
Divide the \(q\)-th equation by \(q!\). In the coefficient vector \((A_j)_{j\in C}\), these equations have matrix
\[
P_{q,j}=\binom jq,\qquad 0\le q<N,\quad j\in C.
\]

List the exponents increasingly as \(c_0<\cdots<c_{N-1}\). The determinant has the exact formula
\[
\det\!\left[\binom{c_j}{i}\right]_{0\le i,j<N}
=\frac{\prod_{0\le i<j<N}(c_j-c_i)}
       {\prod_{i=0}^{N-1}i!}>0.
\tag{2}
\]
Indeed, the row polynomial \(x\mapsto\binom{x}{i}=(x)_{\underline i}/i!\) has degree \(i\) and leading coefficient \(1/i!\). Passing from the monomial evaluation matrix \([c_j^i]\) to these falling-factorial rows is a lower-triangular row operation with diagonal entries \(1/i!\). Its determinant is therefore the ordinary Vandermonde determinant divided by \(\prod i!\), giving (2). In particular \(P\) is invertible, so all \(A_j\) for \(j\in C\) vanish. All coefficients outside \(C\) were already zero, contradicting \(A_n=1\). This proves (1). \square

## 2. Application to every CA polynomial

Let \(f\) be a nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency
\[
\delta=n-M.
\]
Choose one root of multiplicity \(M\), denoted \(A\). For every derivative order \(1\le q<M\), choose \(A\) as its common-root witness; this is valid by multiplicity. For every \(q=M,\ldots,n-1\), choose any Casas–Alvero witness. The boundary-witness lemma in the repository says that these top-order witnesses must be interior root labels.

For each root label \(a_i\), let
\[
S_i=\{q:m_i\le q\le n-1,\ \text{the selected witness for }f^{(q)}\text{ is }a_i\},
\]
where \(m_i\) is its multiplicity. For any other root \(b\) of multiplicity \(m_b\), apply (1):
\[
\boxed{m_i+m_b+|S_i|\le n.}\tag{2}
\]
Consequently, if \(M^{(i)}=\max_{b\ne a_i}m_b\) is the largest multiplicity among the other roots, then
\[
\boxed{|S_i|\le n-m_i-M^{(i)}.}\tag{3}
\]

The low orders \(q<M\) were assigned to \(A\), and are below \(m_A=M\); hence \(S_i\) is exactly the set \(K_i\) of top-order witnesses assigned to \(a_i\), for every root label i. In particular, for every pair of distinct root labels i,j we have the pairwise capacity
\[
m_i+m_j+|K_i|\le n.
\]
Choosing j with the largest multiplicity among the other roots gives
\[
\boxed{|K_i|\le\delta-m_i\quad\text{for every non-maximum root }a_i.}\tag{4}
\]
Equivalently, at least \(m_i\) of the top \(\delta\) derivative orders must be witnessed at *other* interior labels:
\[
\sum_{j\ne i}|K_j|=\delta-|K_i|\ge m_i.\tag{5}
\]
If \(a_i\) itself has maximum multiplicity \(M\), (3) instead gives
\[
|K_i|\le n-M-M_2,
\]
where \(M_2\) is the largest multiplicity among the remaining roots.

This is a mixed interior–boundary restriction: the second root in (1) can be any root, and in particular can be a boundary root of maximum multiplicity. It does not require a second interior label.

### Exactly two interior labels

The existing pairwise Pascal theorem shows that neither of two interior labels can have multiplicity \(M\), so a maximum root is a boundary label. Write the two interior roots as \(a,b\), with multiplicities \(u,v\). Their selected top-order witness sets partition all \(\delta\) orders:
\[
|K_a|+|K_b|=\delta.
\]
Apply (4) to each:
\[
|K_a|\le\delta-u,\qquad |K_b|\le\delta-v.
\]
Consequently
\[
\boxed{|K_a|\ge v,\qquad |K_b|\ge u.}\tag{6}
\]
Thus each interior label must witness at least as many top derivatives as the *other* interior root's multiplicity.

\[
\delta=|K_a|+|K_b|
\le(\delta-u)+(\delta-v),
\]
so we obtain the stronger combined restriction
\[
\boxed{u+v\le\delta=n-M.}\tag{7}
\]
Together with the existing pairwise-interior inequality \(u+v\le M\), this gives
\[
u+v\le\min(M,n-M).
\]
Thus the two interior labels together carry at most the deficiency of the boundary maximum-multiplicity root. This is still a necessary restriction, not an exclusion.
The root hull of a nontrivial polynomial has at least two distinct extreme points, both among the boundary root labels. Since \(A\) is one boundary label, there is another boundary root label whose multiplicity contributes at least one further unit to \(\delta\), beyond \(u+v\). Therefore in fact
\[
\boxed{u+v\le\delta-1.}\tag{8}
\]
Combined with (7), the useful two-interior restriction is \(u+v\le\min(M,\delta-1)\). In particular, a hypothetical CA polynomial with \(M=n-2\) cannot have exactly two interior labels; it must have at least three.


This sharpens the bookkeeping in the existing two-interior-label boundary-maximum reduction. It does not exclude that case: the constraints in (6) are compatible with the available \(\delta\) orders, since the two interior multiplicities are part of the total deficiency.

## 3. Why this does not close the growing-root-count gap

For three or more interior labels, (5) says every non-maximum interior label must have at least its multiplicity many top-order witnesses assigned elsewhere. These are genuine cross-label constraints, but they remain compatible with an increasing number of interior labels and with the near-squarefree profile \(M=2\). If all interior multiplicities are one, each label merely needs one top derivative witnessed away from itself.

A tempting stronger statement would count the same missing Taylor coefficients against *two or more* comparison roots simultaneously. We do not use that claim. The repository's hostile examples for multipoint Pascal extensions show that naive multipoint row-counting can be singular even with distinct interior nodes and extra higher-derivative rows. The proof above deliberately uses exactly two roots, where the Pascal minor is genuinely totally positive.

The remaining general task is to obtain a multi-root Hermite/Pascal statement that incorporates the *complete consecutive family* of high derivative witnesses and survives those hostile sparse examples, or to combine (2) for the same marked labels across different primes. The present inequality alone does not identify the same label across places and does not bound the number of interior labels.

## 4. Sharpness and exact computation

The polynomial inequality (1) is sharp. For any \(1\le u<n\), take
\[
f(X)=X^n-X^u,\quad a=0,\quad b=1,\quad
S=\{u+1,\ldots,n-1\}.
\]
The root at zero has multiplicity \(u\), the root at one is simple, and \(f^{(q)}(0)=0\) for every \(q\in S\). Hence
\[
u+1+|S|=u+1+n-u-1=n.
\]
This is not a CA counterexample; it shows that the numerical bound cannot be improved without using further CA structure.

The exact Python audit enumerates all feasible root multiplicities \(u,v\) (with \(u+v\le n\)) and every subset \(S\subseteq\{u,\ldots,n-1\}\), through degree 14. Whenever \(u+v+|S|>n\), it constructs the square Pascal minor from the proof and computes its determinant by fraction-free Bareiss elimination. The run checks **360,482** incidence patterns; all **180,241** violating patterns have strictly positive integer determinants. It also checks the **190** sharp examples \(X^n-X^u\) through degree 20. This finite audit checks indexing and determinant arithmetic; the closed-form Vandermonde determinant proof above is the all-degree argument.

The Lean module formalizes the arithmetic witness-allocation consequences only; it does not pretend to formalize the complex-polynomial Pascal determinant proof. Its axiom audit is included in the file.
