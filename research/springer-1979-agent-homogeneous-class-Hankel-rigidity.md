# Homogeneous signed class functions have infinite Hankel rank on perfect H

Status: a second exact obstruction to a nonalgebraic signed finite-rank construction, allowing arbitrary nonsemisimple finite-dimensional translation representations. No positive bounded-rank trace construction is established.

Let H be the actual hypothetical faithful Springer group, so H is perfect and has no nontrivial finite quotients. This note only uses those two properties (plus the existence of actual hyperbolic elements for examples).

**Theorem.** Suppose \(f:H\to\mathbb C\) is conjugation-invariant and satisfies
\[
f(h^n)=n\,f(h)\qquad(h\in H,\ n\ge1).
\]
If its Hankel kernel \(f(xy)\) has finite complex rank, then f=0. The representation underlying the finite-rank kernel need not be semisimple or unitary, and no positivity or algebraic dependence on the defining rational matrices is required.

## Proof

Finite Hankel rank gives a finite-dimensional right-translation representation ρ of H, with f a matrix coefficient (evaluation at identity on the vector f). Write C for the algebraic Zariski closure of ρ(H) in GL(V). It is a connected algebraic group because H has no finite quotient. It is algebraically perfect because H is perfect: its algebraic derived subgroup is closed and contains ρ(H), hence is C. Let F be the regular algebraic matrix coefficient on C extending f.

Conjugation invariance of f implies F is a class function on C, by Zariski density of ρ(H)×ρ(H). Likewise for every positive integer n the identity
\[
F(g^n)=nF(g)
\]
holds throughout C, since both sides are regular functions agreeing on a dense subgroup.

Take a Levi decomposition \(C=U\rtimes L\), with unipotent radical U and connected reductive Levi L. Perfectness makes L semisimple, and on Lie algebras
\[
\mathfrak u=[\mathfrak l,\mathfrak u]+[\mathfrak u,\mathfrak u].
\]
Indeed the Lie algebra of the algebraic derived group is the derived Lie algebra in characteristic zero, and \(\mathfrak c=\mathfrak l\ltimes\mathfrak u\), with derived algebra \(\mathfrak l+[\mathfrak l,\mathfrak u]+[\mathfrak u,\mathfrak u]\).

On the unipotent radical the exponential is an algebraic isomorphism \(\mathfrak u\to U\). The function \(q(X)=F(\exp X)\) is a polynomial on \(\mathfrak u\). Since \((\exp X)^n=\exp(nX)\), its power identity gives \(q(nX)=nq(X)\), forcing q to be homogeneous of degree one, hence linear (decompose polynomial into degrees and compare n=2). Class invariance makes this linear functional invariant under \(\operatorname{Ad}(C)\); differentiate to obtain that it vanishes on \([\mathfrak c,\mathfrak u]\). The displayed perfectness equality gives \([\mathfrak c,\mathfrak u]=\mathfrak u\). Thus
\[
F|_U=0.
\]

Let T be a maximal torus of L. Its centralizer \(U^T\) in U is fixed pointwise by T, and exponential identifies it with the zero-weight subspace \(\mathfrak u^T\). The subset \(T U^T\) is algebraically the product \(T\times U^T\): the commuting factors have trivial intersection, and the Levi projection gives its torus coordinate. Restrict F to it and write
\[
G(t,X)=F(t\exp X)=\sum_{\mu\in A} t^\mu P_\mu(X)
\]
as a finite Laurent sum in torus characters, with polynomial coefficients in X∈\(\mathfrak u^T\) and all listed P nonzero. Since t and exp X commute, the n=2 power identity gives
\[
G(t^2,2X)=2G(t,X).
\]
The support of torus exponents on the left is exactly 2A (the coefficients \(P_\mu(2X)\) remain nonzero), while on the right it is A. Thus 2A=A. The torus character lattice is torsion-free and A is finite, hence A⊂{0}; G is independent of t. Evaluating at t=e gives \(G(t,X)=F(\exp X)=0\).

Finally the conjugates of \(T U^T\) contain a Zariski-dense subset of C. To verify this explicitly, take the nonempty open subset of T where t is regular semisimple in L and \(\mu(t)\ne1\) for every nonzero T-weight μ on \(\mathfrak u\); this excludes finitely many proper root/weight kernels. Its L-conjugates form a dense open subset of L (the conditions are Weyl-invariant and hold on a generic maximal torus). Take any g of C whose Levi projection belongs to this set. Jordan decomposition in the algebraic group writes g=su with s semisimple and u unipotent commuting. Functoriality of Jordan decomposition shows that u projects to identity in L and s projects to the given regular semisimple element. Conjugate s into T (all maximal tori of a connected linear algebraic group are conjugate, and semisimple elements lie in maximal tori). The new s is a Weyl-conjugate of the original generic projection. For this t the centralizer of t in U equals \(U^T\): on Lie algebras the fixed subspace consists precisely of zero T-weights by the exclusion of other weight kernels, and exponentiation preserves conjugation. Since u commutes with s it is now in \(U^T\). This proves the density assertion.

By class invariance F vanishes on this dense subset; regularity implies F=0 everywhere. Hence f=0 on H. QED.

## Actual applications and limitations

* On the rational subgroup take \(f_\infty(h)=\log\max(|\lambda_1(h)|,|\lambda_2(h)|)\), where the eigenvalues are those of its defining real SL₂ matrix. This is conjugation-invariant and positively power-homogeneous. It is nonzero on a real hyperbolic element, which H has, so its signed Hankel kernel has infinite rank. On any fixed positive cyclic ray of a hyperbolic element it is merely linear in the exponent; the obstruction is global, not just the cyclic sequence calculation (the full two-sided restriction has the absolute-value behavior).
* The analogous p-adic logarithmic spectral radius, or translation length on the Bruhat–Tits tree, is also power-homogeneous and central. At every prime where H contains a p-hyperbolic element it is nonzero, hence infinite Hankel rank.
* Any nonzero homogeneous quasimorphism or other conjugacy-invariant additive-on-powers real function on H has infinite Hankel rank by the same theorem, regardless of whether it is constructed by rational arithmetic or topology.

Thus one cannot get a finite-rank signed kernel simply by replacing algebraic traces with additive valuations/logarithmic spectral radii/translation lengths. The argument explicitly handles possible nilpotent radical data in the finite-dimensional coefficient algebraic closure; it is not an incorrect assumption that all finite-dimensional representations of H must be semisimple.

This is a negative but actual-H result. It leaves open the original constructive requirement: produce a nonalgebraic, nonhomogeneous bounded-rank signed kernel whose translation representation has a nonstandard irreducible constituent. No such construction is supplied.
