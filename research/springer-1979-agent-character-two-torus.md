# Two rational tori and an explicit unipotent criterion

This is a sufficient criterion, not a proof of Springer 19.79.

Let (S_i) be two nonproportional trace-zero rational two-by-two matrices with (S_i^2=d_i I), (d_i\ne0), and define the norm-one Cayley parametrizations
[
 t_i(x)=(I+xS_i)(I-xS_i)^{-1}=
 \frac{(1+d_ix^2)I+2xS_i}{1-d_ix^2}.
]
The formula is valid when the denominator is nonzero. Direct multiplication and taking traces gives
[
 \operatorname{tr}(t_1(x)t_2(y))-2=
 \frac{4(d_1x^2+d_2y^2+\operatorname{tr}(S_1S_2)xy)}
 {(1-d_1x^2)(1-d_2y^2)}.
]
In particular if the discriminant
[
 D=\operatorname{tr}(S_1S_2)^2-4d_1d_2
]
is a square in Q (including zero), the homogeneous quadratic has a rational isotropic slope (y=rx), (r\ne0). If a subgroup H contains (t_1(x)) and (t_2(rx)) for any nonzero admissible x, their product is nonidentity unipotent. Indeed distinct centralizer tori intersect only in the center, and these finite nonzero Cayley parameters yield neither +I nor -I. Consequently if H contains both full rational tori and the Lie-plane discriminant is square, H has a unipotent.

For (S_1=\begin{pmatrix}a&b\\c&-a\end{pmatrix}), (g=U(s)) and (S_2=gS_1g^{-1}), one obtains (d_1=d_2=d=a^2+bc), (\operatorname{tr}(S_1S_2)=2d-s^2c^2), and (D=s^2c^2(s^2c^2-4d)). This provides a simple exact arithmetic test in the parabolic virtual-conjugation setting.

## Explicit commutator-subgroup test

Take (A=U(2), B=L(2)), (M=A^2BA^{-1}B^{-2}A^{-1}B\in[\langle A,B\rangle,\langle A,B\rangle]). Direct multiplication gives
[
M=\begin{pmatrix}-223&-144\\-48&-31\end{pmatrix},\quad
S=M+127I=\begin{pmatrix}-96&-144\\-48&96\end{pmatrix},\quad S^2=16128 I.
]
With (S_2=A^4S A^{-4}), one has (\operatorname{tr}(SS_2)=-115200), discriminant (110592^2), and slopes (y=7x,x/7). Suppose H contains M and an actual rational transporter (k M k^{-1}=A^4 M A^{-4}). Then (kSk^{-1}=S_2), so H's Cayley parameter sets for the two tori are exactly equal. If this common set contains both x and 7x for any nonzero rational x, a nonidentity unipotent follows. In particular this is automatic for the full rational norm-one torus of M.

The condition is not forced simply by the trace comparison: the centralizer could be cyclic (powers of M), and no finite-index or divisibility condition on this torus has yet been established from the Springer hypothesis. Even if its subgroup has finite index, an arbitrary finite quotient of a rational anisotropic torus need not be congruence, so local approximation alone is not a proof of the required parameter pair.

## Rational-line obstruction to arbitrary transporters

For an H with no nonidentity unipotents, the stabilizer (H_\ell) of a rational line has injective eigenvalue map to Q^*: its kernel consists precisely of upper-triangular unipotents. Hence this stabilizer is abelian and, if it contains any noncentral element, all its elements stabilize the same second rational eigenline. Any explicit words in comparison transporters fixing the same rational line but not commuting therefore yield a nonidentity unipotent via their commutator. This criterion catches particular transporter choices but need not catch arbitrary centralizer twists.

The generic Cayley-twist realization of the finite trace gadget proved earlier is free of nonidentity unipotents over a transcendental rational function field and permits rational specializations avoiding each prescribed finite list of potential unipotent words. Thus no universal finite list of matrix-word identities in the comparison transporters alone can force a nonidentity unipotent; a rational-only proof must exploit arithmetic and allow the witnessing word to depend on the specialization. No such general arithmetic argument has been found here.
