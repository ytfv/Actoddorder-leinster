# Three-consecutive-block witness exclusion

**Status:** a characteristic-zero theorem for one restricted witness pattern; not a proof of the Casas–Alvero conjecture. This note records the mathematical scope behind `Leinster/CasasAlvero/ThreeBlockAuxiliary.lean`.

## The restricted theorem

Let (m\ge2), (v\in\{1,2\}), (w\ge1), and (n=m+v+w). Let (P\) be monic of degree (n) over a characteristic-zero field. Suppose there are three (not necessarily distinct) roots (c,a,b) such that:

| Derivative orders | Chosen common root |
|---|---|
| (1,\ldots,m-1) | (c) |
| (m,\ldots,m+v-1) | (a) |
| (m+v,\ldots,n-1) | (b) |

Then (P(X)=(X-c)^n).

The hypothesis is about the *ordered block pattern*. It does not say that arbitrary assignments of derivative orders to three roots are impossible. In particular, it does not handle a middle block of length at least three, nor witness patterns that return to an earlier root.

## Proof structure

Put (N=n-m=v+w) and (Q=P^{(m)}/(n!/N!)). Since (P) has a root of multiplicity at least (m) at (c), repeated integration gives
[
P(x)=\frac{n!}{N!(m-1)!}\int_c^x (x-y)^{m-1}Q(y)\,dy.
]
If (a=b), the derivative conditions force (Q=(X-b)^N), and the endpoint formula forces (c=b). Otherwise an affine change of variable lets us set (b=0), (a=1), (c=z).

The upper block makes the coefficients of (y^v,\ldots,y^{N-1}) in (Q) vanish; the middle block makes (Q) divisible by ((y-1)^v). Since (Q) is monic of degree (N), this fixes it:
[
Q(y)=y^N-\sum_{j=0}^{v-1}\binom Nj(y-1)^j
=
\begin{cases}
y^N-1,&v=1,\\
y^N-Ny+N-1,&v=2.
\end{cases}
]
The two remaining root conditions (P(0)=P(1)=0) become
[
\int_0^z y^{m-1}Q(y)\,dy=0,
\qquad
\int_z^1(1-y)^{m-1}Q(y)\,dy=0.
]

For (D_j=\binom{m+j}{j}), (b_l=\binom{m+l-1}{l}), and (S_j(z)=\sum_{l=0}^{j-1}b_lz^l), evaluating the two integrals monomial-by-monomial reduces the endpoint equations to a finite polynomial identity. The substitution for a monomial (y^j) is (S_j(z)/D_j).

### One middle order: (v=1)

The equations give
[
z^N=\frac{m+N}{m},\qquad S_N(z)=0.
]
The first relation gives (|z|>1). The coefficients of (S_N) are positive and nondecreasing, so the leading term of ((1-z)S_N(z)) strictly dominates all the other terms when (|z|>1). Thus (S_N(z)\ne0), a contradiction.

### Two middle orders: (v=2)

Here (N\ge3), and the endpoint equations give
[
z^N=\frac{N(m+N)}{m+1}(z-\alpha),\qquad
S_N(z)=\frac{ND_N}{m+1},\qquad
\alpha=\frac{(N-1)(m+1)}{mN}.
]
The second equality and the value of (S_N(1)) imply (|z|>1). A sign argument rules out real (z). Set (u=1/z); then (u) is nonreal and (|u|<1).

For (m=2), eliminating the endpoint expressions gives a real quadratic equation for (u) with positive discriminant, impossible for nonreal (u). The case (N=3) is handled directly from (Q(y)=(1-y)^2(2+y)).

For (m\ge3), (N\ge4), the remaining equation can be written using
[
F(u)=\sum_{j=0}^{N-1}b_{N-1-j}u^j,qquad
d_j=\alpha b_{N-j}-b_{N-j-1}.
]
The sequence (d_j), extended by two terminal zeros, is nonnegative, nonincreasing, and convex. The same convexity is preserved by radial damping (a_j=\rho^j d_j), where (u=\rho e^{i\theta}), (0<\rho<1). A twice-summed-by-parts identity expresses
[
\operatorname{Im}\sum_{j=1}^N d_ju^j
]
as a sum of nonnegative second differences of (a_j) times strictly positive triangular sine sums. Its final term is strictly positive. This contradicts the real value forced by the endpoint equation.

## What the Lean file proves

`Leinster/CasasAlvero/ThreeBlockAuxiliary.lean` formalises the discrete summation-by-parts identity, the closed form and positivity of the triangular sine sums, the sine bound, radial preservation of convexity, the parameter inequality used in the (m\ge4) convexity estimate, and the algebraic elimination used in the (m=2) branch.

It does **not** yet formalise the repeated-integration reduction, the endpoint integral identities, the complete real-root sign argument, or the assembly of these lemmas into the restricted theorem above. The module is now imported by `Leinster.lean`, so the Lean library build will at least check every auxiliary lemma.

## Scope and next gap

This theorem excludes one ordered family of three-block witness assignments in every degree. It is useful because its outer block lengths are unrestricted, but it leaves the central combinatorial difficulty untouched: a general Casas–Alvero polynomial may use many witness roots and an arbitrary word of root labels across derivative orders. No conclusion about the full conjecture follows from this block exclusion.

**Source:** Magicalliuning, [Three consecutive witness blocks for Casas–Alvero polynomials](https://gist.github.com/Magicalliuning/aec207f6fcae1458193e9125d0472d7b), 12 December 2026. The argument there is a written proof; it explicitly does not claim a full formalisation or a resolution of the general conjecture.
