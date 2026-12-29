# Independent audit: tensor observability bound

**Purpose.** Audit the effective deficiency bound in this directory and isolate the quantitative bottleneck that remains for the unrestricted Casas–Alvero conjecture. This note is an independent derivation, not a claim that the unrestricted conjecture is solved.

## 1. Root-indexed generating functions

Let the distinct roots of a monic CA polynomial be (a_1,ldots,a_r), with multiplicities (m_i), and put (N_i=n-m_i). Define
[
G_i(t)=prod_{j\ne i}(1+(a_i-a_j)t)^{m_j}
      =\sum_{k\ge0}g_{k,i}t^k.
]
Since
[
f(a_i+X)=X^nG_i(1/X),
]
we have (g_{k,i}=f^{[n-k]}(a_i)). Thus
[
Y_k:=\prod_{i=1}^r g_{k,i}=0\quad(k\ge1),\qquad Y_0=1.
]
For (1\le k\le n-1), the zero follows from the CA condition; for (k=n), each (g_{n,i}=f(a_i)=0); for (k>n), the coefficients vanish by degree.

Put (d=r-1) and
[
A_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t),\qquad
B_i(t)=A_i(t)\frac{G_i'(t)}{G_i(t)}.
]
Then (\deg A_i=d), (\deg B_i=d-1), (A_i(0)=1), and the leading coefficient of (B_i) is (A_{i,d}N_i), where (A_{i,d}\ne0). Comparing coefficients in (A_iG_i'=B_iG_i) gives
[
(k+1)g_{k+1,i}
=\sum_{j=0}^{d-1}\bigl(b_{i,j}-(k-j)A_{i,j+1}\bigr)g_{k-j,i}.
\tag{1}
]

## 2. State-space recurrence and singularity threshold

For (v_{k,i}=(g_{k,i},g_{k-1,i},\ldots,g_{k-d+1,i})^T), equation (1) defines a companion update
[
v_{k+1,i}=M_i(k)v_{k,i}.
]
Its entries have denominator (k+1), numerator degree at most one, and
[
\det M_i(k)=\pm\frac{A_{i,d}(N_i-k+d-1)}{k+1}.
]
Consequently every update at an integer (0\le k<S) is invertible, where
[
S=\min_i(N_i+d-1)=n-\max_i m_i+r-2.
]

Tensor the (r) states:
[
W_k=\bigotimes_i v_{k,i},\qquad
W_{k+1}=M(k)W_k,\qquad M(k)=\bigotimes_i M_i(k).
]
The row (e=e_1^T\otimes\cdots\otimes e_1^T) satisfies (Y_k=eW_k).

## 3. Observability argument: audit result

Define
[
O_0(k)=e,\qquad O_j(k)=eM(k+j-1)\cdots M(k).
]
The shift operator (T(u)(k)=u(k+1)M(k)) is a semilinear bijection on rational row vectors and sends (O_j) to (O_{j+1}). If the forward span has dimension (s\le D:=d^r), its first (s) rows (O_0,\ldots,O_{s-1}) form a basis: any first dependence propagates forward under (T). Since (T) is bijective, the span is also (T^{-1})-stable. In particular (T^{-L}e) lies in that span for every positive integer (L).

Clearing the denominator of (O_j(k)) by
[
\prod_{h=1}^j(k+h)^r
]
gives a polynomial row of degree at most (rj). A nonzero (s\times s) minor (\Delta(k)) of the first (s) rows therefore satisfies
[
\deg\Delta\le r\sum_{j=0}^{s-1}j
=\frac{rs(s-1)}2.
]
If (S>\deg\Delta), choose (L\in\{1,\ldots,S\}) with (\Delta(L)\ne0). The rational row-span identity for (T^{-L}e) specializes at (L): all forward denominators are nonzero, and Cramer's rule has denominator (\Delta(L)\ne0). Thus (T^{-L}e) annihilates (W_L), because each (O_j(L)W_L=Y_{L+j}=0). But
[
(T^{-L}e)(L)W_L
=eM(0)^{-1}\cdots M(L-1)^{-1}W_L
=eW_0=Y_0=1,
]
a contradiction.

This independently checks the central tensor-observability mechanism and its specialization logic. In particular, the backward row is regular at the chosen integer because all updates (M(0),\ldots,M(L-1)) are invertible, and the forward row-span coefficients are regular because the selected minor is nonzero there.

It follows that
[
n-\max_i m_i\le
\frac{r(r-1)^r((r-1)^r-1)}2-r+2.
\]
The separate prime-power argument in [effective_deficiency_bound.md](effective_deficiency_bound.md) then bounds every fixed-(r) degree.

## 4. Structural compression target

The current estimate uses only (s\le D=(r-1)^r). There is extra structure not used by that dimension bound:
[
O_j(k)=\bigotimes_{i=1}^r
\left(e_1^TM_i(k+j-1)\cdots M_i(k)\right).
]
Every observability row is a decomposable tensor (a point on the Segre variety), and all (r) factors are driven by the same shift parameter (j). The general tensor-space bound (D) ignores the relations among these factor sequences, including the fact that their matrices come from the same (r) root differences and multiplicities.

A concrete next target is to bound the dimension (s) of the span of these decomposable rows, or to construct a nonzero observability minor with degree substantially smaller than (rD(D-1)/2), using those shared-root relations. Any improvement would sharpen the deficiency bound and the resulting lower bound on the number of distinct roots in a hypothetical unbounded family.

This is still a bounded-root result. Even an optimal fixed-(r) bound does not by itself rule out a single counterexample with a large or unbounded number of distinct roots. No amplification of an arbitrary CA counterexample to unbounded degree is currently established.
