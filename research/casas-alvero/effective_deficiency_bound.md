# Effective deficiency bound via tensor recurrences

**Research status:** New candidate stronger structural theorem, independently reconstructed by the coordinator from the arithmetic research track. Not yet externally peer reviewed. The main deficiency bound is now Lean-formalized and locally kernel verified (07:12 UTC; see below). It supplies a shorter route to bounded-distinct-root finiteness, but does not prove unrestricted CA.

**Proposition.** Let \(f\) be a nontrivial monic complex Casas–Alvero polynomial of degree \(n\) with \(r\ge2\) distinct roots of multiplicities \(m_i\). Put \(d=r-1\), \(D=d^r\). Then
\[
n-\max_i m_i\;\le\; \frac{rD(D-1)}2-d+1.
\]

**Proof.** Write distinct roots \(a_1,\ldots,a_r\) and define
\[
G_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t)^{m_j}=\sum_{k\ge0}g_{k,i}t^k,\qquad N_i=n-m_i.
\]
Coefficients beyond degree \(N_i\) are zero and \(g_{0,i}=1\). The Taylor expansion of \(f(a_i+X)\) shows that \(g_{k,i}=f^{[n-k]}(a_i)\) for \(0\le k\le n\). Thus
\[
Y_k:=\prod_{i=1}^r g_{k,i}=0\qquad(k\ge1),\qquad Y_0=1.
\]
For \(k<n\) this is the CA condition; at \(k=n\) and beyond, all the factors are zero.

Set \(A_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t)=\sum_{j=0}^d A_{ij}t^j\) and \(B_i(t)=A_i(t)G_i'(t)/G_i(t)=\sum_{j=0}^{d-1}b_{ij}t^j\). Then \(A_{i0}=1\), \(A_{id}\ne0\), and \(b_{i,d-1}=A_{id}N_i\) (by the logarithmic derivative expression). Comparing coefficients of \(A_iG_i'=B_iG_i\), with negative-index coefficients set to zero, gives
\[
(k+1)g_{k+1,i}
=\sum_{j=0}^{d-1}\big(b_{ij}-(k-j)A_{i,j+1}\big)g_{k-j,i}.
\]
Let \(v_{k,i}\) be the \(d\)-dimensional state \((g_{k,i},g_{k-1,i},\ldots,g_{k-d+1,i})^T\).
Its update \(v_{k+1,i}=M_i(k)v_{k,i}\) is a companion matrix, with numerator entries of degree at most one when given common denominator \(k+1\), and determinant up to sign
\[
\frac{A_{id}(N_i-k+d-1)}{k+1}.
\]
In particular, its earliest nonnegative integer singular update is \(k=N_i+d-1\).

Tensor these \(r\) states, giving \(W_k=\bigotimes_{i=1}^r v_{k,i}\) of dimension \(D=d^r\). Put \(M(k)=\bigotimes_i M_i(k)\), so \(W_{k+1}=M(k)W_k\), and \(Y_k=eW_k\) for the fixed row \(e\) selecting the product of the first coordinates. The matrix \(M(k)\) has numerator entries of degree at most \(r\) with common denominator \((k+1)^r\); it is invertible over \(\mathbb C(k)\) and at integers \(0\le k<S:=\min_i N_i+d-1\).

Define row vectors over the field \(\mathbb C(k)\),
\[
O_0(k)=e,\qquad O_j(k)=eM(k+j-1)\cdots M(k),\quad j\ge1.
\]
The semilinear bijection \(T(v)(k)=v(k+1)M(k)\) sends \(O_j\) to \(O_{j+1}\). If some \(O_j\) is dependent on predecessors, shift the dependence by \(T\) to see that every subsequent row lies in the span of those predecessors. Hence the first \(s\) rows \(O_0,\ldots,O_{s-1}\) form a basis of the full forward span, for some \(s\le D\). This span is preserved by \(T\); since \(T\) is invertible and preserves dimension of a subspace under the coefficient-field automorphism, it is also preserved by \(T^{-1}\). In particular every backward row \(T^{-L}e\) lies in the same span.

Multiply \(O_j\) by its common denominator \(\prod_{h=1}^j(k+h)^r\), yielding a polynomial row of degree at most \(rj\). Choose a nonzero \(s\)-by-\(s\) minor \(\Delta(k)\) of the first \(s\) such rows. Then
\[
\deg\Delta\le r s(s-1)/2.
\]
If \(S>\deg\Delta\), there is an integer \(L\in\{1,\ldots,S\}\) at which \(\Delta(L)\ne0\). All forward denominators are nonzero there. The backward row is well-defined there as well:
\[
(T^{-L}e)(L)=eM(0)^{-1}\cdots M(L-1)^{-1},
\]
since every update at indices 0 through \(L-1\) is invertible. The rational row-span identity for \(T^{-L}e\), using Cramer's rule and the minor \(\Delta\), specializes at \(L\) because all its terms are regular there. But \(O_j(L)W_L=Y_{L+j}=0\) for \(j=0,\dots,s-1\); hence the backward row also vanishes on \(W_L\). That says \(Y_0=0\), contradicting \(Y_0=1\).

Therefore
\[
S=n-\max_i m_i+d-1\le \deg\Delta\le rD(D-1)/2,
\]
which proves the bound.

## Consequences and remaining gap
For fixed \(r\) the deficiency is uniformly bounded, without analytic multiscale arguments. In any unbounded sequence of fixed root-count counterexamples we can choose a subsequence with fixed positive deficiency. The Chevalley/prime-degree argument in Section 4 of [bounded_distinct_root_finiteness.md](bounded_distinct_root_finiteness.md) then excludes it. This yields a shorter candidate proof of Chellali's bounded-root finiteness surmise, with an explicit deficiency bound.

To close unrestricted CA requires additional control uniform in the growing number of distinct roots or a transformation from a single counterexample to unbounded degree with bounded root count. The tensor dimension grows rapidly with \(r\), and simple power inflation does not preserve CA. No full solution is yet justified.


## Effective finite algorithm for each fixed root-count bound

The tensor proof has now been independently checked by another specialist, which verified the row-denominator and backward-specialization steps.

Fix a bound \(R\) on distinct roots. For each \(2\le r\le R\), the proposition supplies an integer upper bound \(B_r\) on deficiency. For each \(1\le\delta\le B_r\), consider the parameterized polynomial \(x^{T-\delta}Q(x)\), where \(T\) is a degree parameter, \(Q(x)=x^\delta+q_1x^{\delta-1}+\cdots+q_\delta\), and \(q_\delta\ne0\). As algebraic equations, encode one witness \(w_j\) for each remaining degree-\(j\) normalized derivative (\(1\le j\le\delta\)):
\[
w_jQ(w_j)=0,\qquad
\sum_{\ell=0}^j (j)_\ell q_\ell w_j^{j-\ell}\frac{(T)_\delta}{(T)_\ell}=0,\quad q_0=1.
\]
Each falling-factorial ratio is the explicit polynomial product of the remaining factors, so these equations are polynomial in \(T\) and the other variables. Include auxiliary inverse variables for \(q_\delta\) and \((T)_\delta\).

Over \(\mathbb Q(T)\) the ideal must be the unit ideal: if the generic fiber were nonempty, its projection to the complex degree line would be dense constructible and hence cofinite. A sufficiently large prime value of \(T\) would then give a genuine nontrivial prime-degree CA polynomial, contradicting the established theorem. A terminating exact Gröbner-basis computation over \(\mathbb Q(T)\) thus yields a Nullstellensatz certificate \(1=\sum R_i E_i\). Clearing its finitely many denominators gives a nonzero polynomial \(D_\delta(T)\in\mathbb Q[T]\) that vanishes at every integer candidate degree \(n>\delta\).

For each deficiency, enumerate those finitely many integer roots and solve the specialized equations by exact elimination. Every retained characteristic-zero witness system is a genuine counterexample (for the fixed root-count question, also check the count of distinct roots). Thus for any fixed root-count bound \(R\), there is a provably terminating procedure which either excludes all such counterexamples or finds a genuine example. This strengthens non-effective finiteness; it does not give a uniform algorithm that terminates in the no-counterexample case when \(R\) is unbounded.


## Simpler explicit degree bound from prime-power divisors

There is an elementary way to bound the degrees, avoiding even symbolic elimination. Let \(\delta=n-\max m_i\ge1\). After translating a root of maximal multiplicity to zero, write \(f=X^{n-\delta}Q(X)\), \(Q=X^\delta+a_1X^{\delta-1}+\cdots+a_\delta\), \(a_\delta\ne0\). Suppose a prime power \(p^e\) divides \(n\) and \(p^e>\delta\). Algebraize the finite system of roots, witnesses and nonvanishing constraints over \(\overline{\mathbb Q}\) by the weak Nullstellensatz, and scale by a nonzero root of maximal \(p\)-adic absolute value in an embedding into \(\overline{\mathbb Q}_p\), so every root/witness is integral and one nonzero root is a unit.

For each \(1\le j\le\delta\), evaluate the Hasse derivative of order \(n-j\) at a chosen integral witness \(w_j\):
\[
0=\sum_{i=0}^j\binom{n-i}{j-i}a_i w_j^{j-i},\quad a_0=1.
\]
Lucas's theorem gives \(\binom nj\equiv0\pmod p\) for \(1\le j\le\delta<p^e\). Inducting on \(j\), all remaining summands except \(a_j\) vanish in the residue field, so every \(a_j\) reduces to zero. Then \(Q\) reduces to \(X^\delta\), contradicting the existence of a nonzero unit root.

Hence every prime power dividing \(n\) is at most \(\delta\). In particular,
\[
n\mid\operatorname{lcm}(1,2,\ldots,\delta).
\]
Combining with the proven tensor recurrence deficiency bound \(B_r=\frac{rD(D-1)}2-r+2\), \(D=(r-1)^r\), gives the explicit bound
\[
\boxed{n\le\operatorname{lcm}(1,\ldots,B_r)}.
\]
If \(B_r=0\), no nontrivial example with \(r\) roots exists. The elementary prime-power multiplicity restriction may be established prior work, but its combination with the tensor recurrence supplies an effective resolution of the bounded-root finiteness problem in this argument. For growing degrees, \(B_r\le r^{2r+1}\) and \(\operatorname{lcm}(1,\ldots,B_r)\le B_r!\) imply \(r=\Omega(\log\log n/\log\log\log n)\) along any hypothetical unbounded sequence.


## Obstruction to generic polynomial observability-rank compression

Consider the root coordinates \(a_1,\dots,a_r\) algebraically independent, with any positive multiplicities. Let \(L_i\) be the leading coefficient in T of numerator companion matrix \(U_i(T)\). Its characteristic polynomial is \(\prod_{j\ne i}(\lambda+(a_i-a_j))\) (the coefficients come from \(A_i\)), so its eigenvalues \(a_j-a_i\) are simple and nonzero, and each companion eigenvector has nonzero first coordinate.

For the tensor leading matrix \(L=\bigotimes_iL_i\), eigenvectors correspond to maps \(\phi:[r]\to[r]\), \(\phi(i)\ne i\). Their eigenvalues are \(\prod_i(a_{\phi(i)}-a_i)\), and the observation row e does not annihilate any such tensor eigenvector. Fix \(\phi(1)=2,\phi(2)=1\); independently choose \(\phi(i)\in\{1,2\}\) for every i≥3. Their \(2^{r-2}\) eigenvalue products are distinct over the rational-function field by unique factorization into pairwise nonassociate linear forms. Vandermonde then gives row independence of \(eL^j\) for \(j=0,\ldots,2^{r-2}-1\).

The polynomial forward row \(R_j(T)\) has leading coefficient \(eL^j\) in degree rj, so the same row independence holds generically over the fraction field: a corresponding minor has nonzero leading coefficient. Hence generic observability rank is at least \(2^{r-2}\). A uniform polynomial-in-r bound cannot come solely from generic rank compression of this tensor system. Need additional CA witness restrictions or genuinely different structure. This is an obstruction to this particular proof shortcut, not a negative result about the conjecture.


## Sharper degree estimate from forced negative roots of the observability minor

A further independently derived refinement (proof checked by the coordinator) removes forced factors from the degree budget. Let s be the generic observability rank, d=r−1, D=d^r. Let \(\beta_1\le\cdots\le\beta_D\) be the multiset of integers \(\ell=0,\ldots,r\), with multiplicity \(\binom r\ell(d-1)^\ell\). For the numerator companion \(U_i(T)\) at T=−1, the subdiagonal vanishes, the first row has nonzero last entry \(A_{id}(N_i+d)\), and determinant vanishing order is exactly d−1. Its local Smith exponents are therefore one 0 and d−1 copies of 1. Tensoring the diagonal Smith forms shows the exponents for U(T) at −1 are exactly the above multiset.

For each h=0,…,s−2, at T=−h−1, the last q=s−h−1 observation rows \(R_{h+1},\ldots,R_{s-1}\) share the right matrix factor U(T+h)⋯U(T). Cauchy–Binet shows every q×q minor of these rows is divisible by \((T+h+1)^{\beta_1+\cdots+\beta_q}\), using the Smith exponents of U(T+h). Laplace expansion along these q rows gives the same forced factor in the chosen s×s observation minor Δ. These negative roots are disjoint from the positive forced roots \(1,\ldots,S\) proved above. Subtracting their total multiplicities yields
\[
S\le\frac{rs(s-1)}2-\sum_{q=1}^{s-1}\sum_{j=1}^{q}\beta_j
=\sum_{j=1}^{s-1}(s-j)(r-\beta_j).
\]
The bound is monotone in s≤D. Taking s=D gives a sharper explicit estimate; a simpler estimate is
\[
S\le(D-1)\sum_{j=1}^{D}(r-\beta_j)
=(D-1)r d^{r-1},
\qquad n-\max m_i\le r d^{r-1}(D-1)-r+2.
\]
This improves the original bound by an asymptotic factor at least about \((r-1)/2\), though still grows exponentially and does not resolve unrestricted CA.


## Convex-hull reduction of the tensor dimension

Let t be the number of distinct roots in the relative interior of the convex hull of all root labels. A boundary root \(a_i\) cannot witness derivative order \(j\ge m_i\). Indeed, differentiating a polynomial preserves the centroid (when the derivative is nonconstant), and any new critical root not already a root lies in the relative interior of the convex hull of its roots, by the positive distance-weighted convex-combination formula. The original centroid is in the relative interior of the original hull, so no derivative of positive degree can have all its roots on an original supporting hyperplane. A boundary root persists only through its original multiplicity, not as a newly created boundary root. This also holds for the collinear case by using relative interiors. Hence for \(1\le k\le\delta=n-\max m_i\), all Hasse witnesses must be among the t interior labels. If t=0 a nontrivial CA polynomial is immediately impossible.

Tensor just those t companion states; then D=d^t, generic rank s≤D, and the output vanishes for 1≤k≤δ. In the minor argument positive indices L only need lie in 1≤L≤δ−s+1 so every forward output used is zero. The backward matrices are invertible throughout that interval. The same negative Smith factors now use multiset \(\beta_j\) with multiplicities \(\binom t\ell(d-1)^\ell\). Thus
\[
\delta\le s-1+\sum_{j=1}^{s-1}(s-j)(t-\beta_j)
\le D-1+t d^{t-1}(D-1).
\]
(The inequality is immediate if \(\delta<s\).) For bounded interior root count t this is polynomial in total root count r, a genuine improvement over generic tensor rank. It does not control configurations with an increasing number of interior labels and is not a full solution.


## Kernel verification, 29 December 2026 07:12 UTC
[CACompanionStateBound.lean](CACompanionStateBound.lean), commit 880c25ffb3fac6069d9202a1a714fdebd14d29fb, contains the integrated 1,416-line formal proof. The final declaration CasasAlvero.CACompanionStateBound.factorized_CA_deficiency_bound takes only an injective finite family of roots over a characteristic-zero field, positive multiplicities, distinguished largest multiplicity, r>=2, and the actual Hasse derivative common-root hypotheses for the factorized monic polynomial. It proves n-M+(r-2)<=r D(D-1)/2, D=(r-1)^r. All product logarithmic derivative identities and leading coefficients are proved internally, as is the Taylor coefficient connection to Hasse derivatives and complete zero-cover. Local pinned Lean4.38.0-rc2 compilation exited 0; #print axioms for final theorem returned exactly propext, Classical.choice, Quot.sound. No sorry, user axioms, or native_decide. This is the main deficiency bound, not the stronger negative-Smith/interior refinements nor the full CA theorem. Uniform control as r grows remains open. GitHub Actions may be queued/cancelled due consecutive research commits; local kernel evidence is separate.
