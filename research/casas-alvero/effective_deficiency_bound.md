# Effective deficiency bound via tensor recurrences

**Research status:** New candidate stronger structural theorem, independently reconstructed by the coordinator from the arithmetic research track. Not yet externally peer reviewed or Lean-formalized. It supplies a shorter route to bounded-distinct-root finiteness, but does not prove unrestricted CA.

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
