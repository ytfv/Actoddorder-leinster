# Three consecutive witness blocks: an all-degree exclusion

**Status:** independently audited special-case theorem; the full conjecture remains open.  
**Scope:** three consecutive blocks of derivative orders, with the middle block of length one or two. This is not a classification of arbitrary witness words.

## Theorem

Let (m\ge2), (v\in\{1,2\}), (w\ge1), and (n=m+v+w). Let (P\in K[X]) be monic of degree (n), where (K) has characteristic zero. Suppose there are (c,a,b) in an extension of (K) such that:

| Derivative orders | A common root of (P) and that derivative |
|---|---|
| (1,\ldots,m-1) | (c) |
| (m,\ldots,m+v-1) | (a) |
| (m+v,\ldots,n-1) | (b) |

Then (P=(X-c)^n).

The marked roots are allowed to coincide. The assertion is only about this prescribed consecutive-block pattern; it does not cover arbitrary assignments of derivative orders to roots.

## Reduction to two endpoint equations

All coefficients and marked roots generate a finitely generated characteristic-zero field, which embeds in (\mathbb C). We may therefore work over (\mathbb C). Ordinary and Hasse derivatives have the same zeros in characteristic zero.

Put (N=n-m=v+w) and
[
Q(X)=\frac{P^{(m)}(X)}{n!/N!}.
]
Then (Q) is monic of degree (N). The first block says that (P) has a zero of multiplicity at least (m) at (c), so repeated integration gives
[
P(X)=\frac{n!}{N!(m-1)!}\int_c^X (X-y)^{m-1}Q(y)\,dy. \tag{1}
]

If (a=b), the middle and final blocks say that (Q^{(j)}(b)=0) for every (0\le j<N), hence (Q=(X-b)^N). Substituting (X=b) in (1), and using (P(b)=0), gives (c=b); thus (P=(X-b)^n).

Now suppose (a\ne b). An affine change of variable and monic rescaling let us take (b=0), (a=1), and (c=z). The last block forces the Taylor coefficients of (Q) at zero in degrees (v,\ldots,N-1) to vanish; the middle block forces a zero of order at least (v) at one. Therefore
[
Q(y)=y^N-\sum_{j=0}^{v-1}\binom Nj(y-1)^j
=
\begin{cases}
y^N-1,&v=1,\\
y^N-Ny+N-1,&v=2.
\end{cases} \tag{2}
]
For either value of (v), (Q) has a strict constant sign on (0<y<1): it is negative for (v=1); for (v=2), its derivative is (N(y^{N-1}-1)<0) there and (Q(1)=0), so it is positive. The endpoint conditions (P(0)=P(1)=0), together with (1), are
[
\int_0^z y^{m-1}Q(y)\,dy=0,
\qquad
\int_z^1(1-y)^{m-1}Q(y)\,dy=0. \tag{3}
]
In particular (z\ne0,1).

For (j\ge0), set
[
D_j=\binom{m+j}{j},\qquad
b_j=\binom{m+j-1}{j},\qquad
S_j(z)=\sum_{\ell=0}^{j-1}b_\ell z^\ell
quad(S_0=0).
]
For a monomial (y^j), the first integral in (3), after multiplication by (m/z^m), contributes (b_jz^j/D_j). The second, after multiplication by (m/(1-z)^m), contributes (D_j^{-1}\sum_{\ell=0}^j b_\ell z^\ell). The latter identity follows by differentiating
((1-z)^m\sum_{\ell=0}^j b_\ell z^\ell) and using
((\ell+1)b_{\ell+1}=(m+\ell)b_\ell).
Subtracting the two equations gives the equivalent pair
[
\sum_j q_j\frac{b_jz^j}{D_j}=0,
\qquad
\sum_j q_j\frac{S_j(z)}{D_j}=0, \tag{4}
]
where (Q(y)=\sum_jq_jy^j).

## Case (v=1)

Here (Q=y^N-1), so (4) becomes
[
z^N=\frac{m+N}{m},\qquad S_N(z)=0. \tag{5}
]
The first equation gives (|z|>1). But
[
(1-z)S_N(z)
=b_0+\sum_{\ell=1}^{N-1}(b_\ell-b_{\ell-1})z^\ell-b_{N-1}z^N.
]
All coefficients in the lower-degree part are positive, and their sum is (b_{N-1}). For (|z|>1), the modulus of that lower-degree part is at most (b_{N-1}|z|^{N-1}), strictly smaller than the modulus (b_{N-1}|z|^N) of the leading term. Thus (S_N(z)\ne0), contradicting (5).

## Case (v=2)

Now (N\ge3), (Q=y^N-Ny+N-1), and (4) gives
[
z^N=\frac{N(m+N)}{m+1}(z-\alpha),
\qquad
S_N(z)=\frac{ND_N}{m+1},
\qquad
\alpha=\frac{(N-1)(m+1)}{mN}. \tag{6}
]
Since (S_N) has positive coefficients and
[
S_N(1)=\binom{m+N-1}{m}=\frac{ND_N}{m+N}
<\frac{ND_N}{m+1},
]
the second equation in (6) implies (|z|>1).

There is no real solution (z) of (3). For (z>0), the first integral is strictly positive. For (z<0) and even (N), (Q(y)>0) on the negative axis, so the first integral is nonzero. For odd (N), (Q) has exactly one negative zero (\tau<-1), with (Q<0) on (( -\infty,\tau)) and (Q>0) on ((\tau,0]). If the first integral vanishes, necessarily (z<\tau). The function
[
R(y)=\left(\frac{1-y}{-y}\right)^{m-1}
]
is strictly increasing on ((z,0)). Subtracting (R(\tau)) times the vanishing first integral (written with positive weight ((-y)^{m-1})) shows
[
\int_z^0(1-y)^{m-1}Q(y)\,dy>0.
]
The integral from zero to one is also positive, contradicting the second equation in (3). Thus (z) is nonreal.

Set (u=1/z), so (0<|u|<1), and define
[
F(u)=\sum_{j=0}^{N-1}b_{N-1-j}u^j.
]
Equations (6) are equivalent to
[
u^{N-1}(1-\alpha u)=\frac{m+1}{N(m+N)},
\qquad
(1-\alpha u)F(u)=\frac{D_N}{m+N}. \tag{7}
]

### Exceptional subcases

If (m=2), then
[
(1-u)^2F(u)=N-(N+1)u+u^{N+1}.
]
Using the first equation of (7) to replace
((1-\alpha u)u^{N+1}) by (3u^2/(N(N+2))), the second equation reduces to
[
(2N+5)u^2-3(N+2)u+(N+2)=0.
]
Its discriminant is ((N+2)(N-2)>0), so both roots are real, contradicting the nonreality of (u).

If (N=3), then (Q=(1-y)^2(2+y)), and direct integration gives
[
\int_z^1(1-y)^{m-1}Q(y)\,dy
=(1-z)^{m+2}\left(\frac3{m+2}-\frac{1-z}{m+3}\right).
]
Since (z\ne1), this forces (z) to be real, again a contradiction.

### The case (m\ge3), (N\ge4)

Put (b_j=0) for (j<0), and
[
d_j=\alpha b_{N-j}-b_{N-j-1}\quad(j\ge1),
\qquad d_{N+1}=d_{N+2}=0.
]
The second equation of (7) becomes
[
b_{N-1}-\sum_{j=1}^N d_ju^j=\frac{D_N}{m+N}. \tag{8}
]
We show that the imaginary part of the sum in (8) is strictly positive.

For (s=N-j\ge0), Pascal's identity gives
[
d_j-2d_{j+1}+d_{j+2}
=\alpha\binom{m+s-3}{m-3}
-\binom{m+s-4}{m-3}, \tag{9}
]
where the second binomial is zero when (s=0). If (m=3), then (\alpha=4(N-1)/(3N)\ge1), so (9) is nonnegative. If (m\ge4), (9) is nonnegative exactly when
[
1-\alpha\le\frac{m-3}{m+s-3}.
]
When (1-\alpha>0), use (s\le N-1) and
[
mN(m-3)-(m-N+1)(m+N-4)
=(N-1)(m(m-3)+N-4)>0.
]
When (1-\alpha\le0), the inequality is immediate. Hence (d_j) is convex. Its last two values are zero and (d_N=\alpha>0), so it is also nonnegative and nonincreasing.

Write (u=\rho e^{i\theta}), after complex conjugation if needed, with (0<\rho<1) and (0<\theta<\pi). The damped sequence (a_j=\rho^jd_j) remains convex, because
[
a_j-2a_{j+1}+a_{j+2}
=\rho^j\left[
\rho^2\Delta^2d_j
+2\rho(1-\rho)(d_j-d_{j+1})
+(1-\rho)^2d_j
\right]\ge0.
]
Its final second difference is strictly positive, since (d_N=\alpha>0).

For every (L\ge1), the triangular sine sum
[
T_L=\sum_{j=1}^L(L+1-j)\sin(j\theta)
=\frac{(L+1)\sin\theta-\sin((L+1)\theta)}
{2-2\cos\theta}
]
is positive. Indeed, (\sin\theta>0), (2-2\cos\theta>0), and
(|\sin(k\theta)|<k\sin\theta) for (k\ge2), by induction from the sine addition formula and (|\cos\theta|<1).

Two summations by parts now give
[
\operatorname{Im}\sum_{j=1}^Nd_ju^j
=\sum_{L=1}^N
(a_L-2a_{L+1}+a_{L+2})T_L>0,
]
because every summand is nonnegative and the last is positive. This contradicts (8), whose right-hand side is real. The theorem follows.

## Formalisation status and next gap

`ThreeBlockAuxiliary.lean` formalises the discrete summation-by-parts identity, the triangular sine-sum formula and positivity, radial preservation of convexity, and the quadratic elimination in the (m=2) case. It does **not** yet formalise the polynomial integration reduction, the binomial-sequence convexity calculation (9), or the assembly of the full theorem. The theorem above is therefore recorded as an independently audited written proof, not as a Lean-verified theorem.

This result excludes one structured family of witness words in every degree. The next useful step is to connect its block pattern to the support/witness-word stratification in Marashdeh's reduction and identify which remaining words are not covered.

## Provenance

The proof pattern was first located in the public research note [“Three consecutive witness blocks for Casas–Alvero polynomials”](https://gist.github.com/Magicalliuning/aec207f6fcae1458193e9125d0472d7b), dated 12 December 2026. The argument above has been rederived and its binomial, integral, convexity and sine-sum identities checked independently for this repository. No priority or novelty claim is made.
