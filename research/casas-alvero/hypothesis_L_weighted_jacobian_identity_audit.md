# Hypothesis L: exact weighted Jacobian identity and the remaining obstruction

Date: 2026-12-29

## Status

This is a checked refinement of the blow-up audit for Ghosh's Hypothesis L.
It does **not** prove Hypothesis L and does **not** give a counterexample in
the elementary-symmetric family. Its purpose is to record an exact
polynomial identity behind the weighted tangent relation and to isolate
why the all-ones isolated-fibre premise is not enough by a generic
deformation argument.

## Setup

Put q=n-2, d_i=n-i, alpha_i=z_{j_i}, and
\[
 E_i=e_{d_i}((z_k-alpha_i)_{k=1}^n),\qquad
 F_i=e_{d_i+1}((z_k-alpha_i)_{k=1}^n),\qquad
 Gamma_i=F_i-alpha_i E_i.
\]
Then Q_{i,c}=E_i+c_i Gamma_i, with E_i and Gamma_i homogeneous of degrees
d_i and d_i+1. Two coordinates, z_{j_1} and z_u, are identically zero.

## Exact derivative identity

Let
\[
 \phi_t(x)=\frac{(1-t)x}{1-tx},\qquad
 v_k=z_k^2-z_k,\qquad S_1=\sum_{k=1}^n z_k.
\]
The vector field v preserves both omitted zero coordinates. For every i,
the following identity holds polynomially on the whole coordinate space:
\[
 \boxed{
 D E_i(z)[v(z)]
 =\big(S_1-d_i-(i+1)alpha_i\big)E_i(z)
   -(d_i+1)Gamma_i(z).
 }
 \tag{1}
\]

### Derivation

Ghosh's Möbius identity (Lemma 5.1, equation (5.8)) says, for d=d_i
and alpha=alpha_i,
\[
\begin{aligned}
&e_d((\phi_t(z_k)-\phi_t(alpha))_{k=1}^n)\\
&=\frac{(1-t)^d}{(1-t alpha)^d D(t)}
  \sum_{r=0}^{n-d}(-t)^r
  {d+r\choose d}(1-t alpha)^{n-d-r}
  e_{d+r}((z_k-alpha)_{k=1}^n),
\end{aligned}
\]
where D(t)=prod_k(1-t z_k). Differentiate at t=0. The logarithmic
derivative of the prefactor is
\[
-d+d alpha+S_1.
\]
The r=0 summand contributes an additional -(n-d)alpha E_i, and the
r=1 summand contributes -(d+1)F_i. All r>=2 summands have zero
first derivative. Hence
\[
 D E_i[v]=(S_1-d+(2d-n)alpha)E_i-(d+1)F_i.
\]
Substitute F_i=Gamma_i+alpha E_i and d=n-i to obtain (1).

In particular, at any common zero p of all E_i,
\[
 J(p)v(p)=-D_0 Gamma(p),\qquad
 D_0=diag(d_2+1,\ldots,d_{n-1}+1),
 \tag{2}
\]
where J is the q-by-q Jacobian of (E_2,...,E_{n-1}) in the remaining
coordinates. Euler's identity also gives J(p)p=0.

If rank J(p)=q-1 and lambda spans its left kernel, (2) implies
\[
 \sum_{i=2}^{n-1}lambda_i(d_i+1)Gamma_i(p)=0.
 \tag{3}
\]
This is the **weighted** cokernel relation.

## Why this does not settle the all-ones fibre

In the blow-up chart y=t omega, the all-ones equations are
\[
 E_i(omega)+t Gamma_i(omega)=0.
\]
A branch omega(t)=p+t w+O(t^2) through a homogeneous common zero p
would require
\[
 J(p)w+Gamma(p)=0.
\]
When rank J(p)=q-1, its cokernel obstruction is instead
\[
 \sum_{i=2}^{n-1}lambda_i Gamma_i(p)=0.
 \tag{4}
\]
The coefficients d_i+1=n+1-i in (3) are not constant, so (3) does not
imply (4). Thus the exact Möbius tangent identity alone cannot turn a
homogeneous zero into a branch of the fixed c=1 fibre.

This distinction is exactly what the grid records. If the first nonzero
shifted elementary-symmetric coefficient in component i occurs at
offset r_i, the Möbius arc has limiting coefficient
c_i(0)=(d_i+1)/r_i, which is a grid value. The fixed all-ones fibre asks
for all c_i(0)=1; the grid construction does not do that.

## Local-algebra reading

The hypothesis that Q_{1} has an isolated zero says that the ideal
(E_i+Gamma_i : 2<=i<=n-1) is m-primary in the local ring at y=0.
It does not say that the initial homogeneous forms E_i generate an
m-primary ideal: cancellations among the Q_i can create higher-order
initial generators. This is possible for arbitrary forms with the same
degree pattern, as shown by the abstract model in
[ hypothesis_L_blowup_first_order_obstruction.md ].

In the actual elementary-symmetric family, a proof must therefore add
a genuinely new identity controlling the unweighted obstruction (4),
or its higher-order analogue at singular projective zeros, from the
shared marked-root configuration. No such identity is established here.

## Audit conclusions

1. Formula (1) is an exact polynomial identity, not only an identity
   modulo (E_2,...,E_{n-1}).
2. At a homogeneous common zero it gives the weighted relation (3).
3. The fixed all-ones blow-up requires the different relation (4).
4. The difference is not a technicality: the existing abstract
   two-variable model has isolated all-ones fibre and a nonzero arc at
   a grid point, while not being realised by any verified word and
   unused index in the Casas-Alvero family.
5. Accordingly this note is a method audit only. It neither proves nor
   disproves Hypothesis L.
