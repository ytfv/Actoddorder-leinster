# Actual finite union of cyclic orbits: all-order mixed-bracket deformation by private primes

Status: positive extension of the fixed actual cyclic trace deformation to an arbitrarily large **finite union of cyclic left-orbits**, including all cross brackets and all repeated differences of cyclic shifts. The new orbit representatives are selected from actual H by simultaneous private-prime congruences. This is not yet a deformation preserving arbitrary mixed left multiplication by those representatives, so it does not contradict the full Springer hypothesis.

Let H be the hypothetical actual rational Zariski-dense subgroup, and choose a fixed finitely generated Zariski-dense F₀≤H with strong approximation outside finitely many primes. Use the preceding Lucas primitive-divisor construction of a fixed \(h\in F_0\) of infinite order, trace \(t\), such that all rational \(U_m(t)\), m≥2, are multiplicatively independent modulo signs. Here \(U_0=0,U_1=1,U_{m+1}=tU_m-U_{m-1}\). No global commensuration or integral-intersection hypothesis is used.

Choose a fixed primitive integral vector v not on either h-eigenline. Put \(w_0=v\) and \(d_0=\det(v,hv)\ne0\).

**Theorem.** For any finite numbers r≥1 and M≥1 and any formal order N≥1 (also for formal power series), one can find actual \(g_1,\ldots,g_r\in F_0\), put \(w_i=g_i v\), and construct an odd multiplicative map
\[
\phi:\mathbb Q^\times\to R_N^\times,\qquad R_N=\mathbb C[\epsilon]/(\epsilon^{N+1})
\]
such that:
* the projective orbit points \(h^k w_i\), \(0\le i\le r,\ 0\le k\le M\), are all distinct;
* the transformed determinants \(\phi(\det(h^k w_i,h^\ell w_j))\) satisfy **all** rank-two Plücker equations on this entire finite set, exactly over R_N;
* they are realized by the orbits of one determinant-one companion matrix \(h'\) with \(\operatorname{tr}h'=t+\epsilon\) acting on chosen vectors \(w_i'\in R_N^2\). In particular the transformed brackets are invariant under simultaneous left h-shifts whenever the shifted indices remain in the window, including all repeated cyclic differences;
* this changes the fixed actual trace t with derivative 1, and works to arbitrary formal order N (one can use C[[ε]]).

The theorem deliberately does **not** claim invariance under left multiplication by the selected g_i or any arbitrary finite H pattern containing their mixed products.

## 1. Finite family of scalar bracket types

For i<j and −M≤m≤M let
\[
B_{ij}(m)=\det(w_i,h^m w_j),
\]
and for i≥1 let \(d_i=\det(w_i,h w_i)\). All brackets in the desired window are either one of these cross types, the negative of one with reversed indices/exponent, or
\[
\det(h^k w_i,h^\ell w_i)=U_{\ell-k}(t)d_i,
\]
where for i=0 use the fixed d₀. This identity is exact by determinant preservation and Cayley–Hamilton. Each cross type records all repeated occurrences due to common h-shifts only once.

We choose the g_i so that the finite list of all \(B_{ij}(m)\) and \(d_i\) has private prime valuations, making their multiplicative assignments independent of the finite cyclic coefficients in this window and d₀.

## 2. Private primes for cross-bracket types

For each type \((i,j,m)\), choose a distinct sufficiently large good prime q outside:
* the denominator and strong-approximation exception primes of F₀;
* all primes in nonzero \(U_a(t)\) for \(1\le a\le4M+4\);
* the discriminant of h and the numerator/denominator support of d₀;
* all other private primes already chosen.

There are infinitely many possible such primes (only finitely excluded). Mod q the matrix h has distinct eigenvalues over the algebraic closure, and its projective order is greater than 4M+4: otherwise a nonzero \(U_a(t)\) with small a would vanish, by Cayley–Hamilton. Every noneigenline has an orbit of this full projective length (a nonscalar power has the same eigenlines). The line of v mod q is a noneigenline because d₀ is a unit.

Prescribe reductions of the projective w_i as follows. Force
\[
[w_j]=h^{-m}[w_i]
\]
mod q, so the one target bracket vanishes. If i=0 the first line is the fixed v. Otherwise choose [w_i] a noneigenline whose short h-shifts avoid the fixed v orbit in the required range. In either case choose every remaining representative line to be a noneigenline outside the finitely many short h-shifts of lines already selected. This is possible for sufficiently large q since there are q+1 projective lines and only a bounded number (depending on r,M) excluded at each choice. The large projective order guarantees that for the one forced pair, no other exponent in [−M,M] gives an extra equality. Hence **exactly the desired cross type** among the list vanishes mod q, all other cross types and base d_i being units.

Lift the chosen primitive vectors mod q to mod q². Adjust the lift of the free w_j by q times a suitable vector to make the one target determinant have valuation exactly one, rather than ≥2: the determinant depends linearly and nontrivially on this lift, because \(h^m\) is invertible and the other column primitive. This adjustment leaves all previously arranged unit conditions mod q unchanged. Since v is primitive, every prescribed primitive vector mod q² can be realized as g_i v with \(g_i\in SL_2(\mathbb Z/q^2\mathbb Z)\) (complete a primitive vector to a determinant-one basis).

Thus for the target cross type we have prescribed residues of all g_j modulo q² giving valuation 1 for it and valuation 0 for every other listed scalar type.

## 3. Private primes for the base within-orbit brackets

For each i≥1 choose another distinct sufficiently large good prime q satisfying the same exclusions, now also requiring h's characteristic quadratic to split mod q. There are infinitely many primes splitting its fixed quadratic eigenfield (or all sufficiently good primes in the split rational case). Again h has distinct eigenvalues and large projective order.

Choose the line of w_i to be one eigenline modulo q; then d_i vanishes. All other representatives, including the fixed v, are noneigenlines and can be chosen with short h-orbits avoiding each other, as above. Every cross bracket and every other d_j is then a unit. Lift w_i mod q² off that simple projective root of the homogeneous quadratic \(\det(w,h w)\) to make d_i have valuation exactly one. The two eigenlines are distinct, so this root is simple; adjusting by q times a transverse vector gives the required lift. Complete to determinant-one matrices g_j mod q².

These prescriptions use one separate prime for each of finitely many scalar types. By strong approximation of F₀ jointly at the chosen good primes, choose actual \(g_1,\ldots,g_r\in F_0\) with all the prescribed residues simultaneously. Each target scalar now has a prime valuation 1 private to itself and outside the support of \(-1,d_0,U_a(t)\) for the finite range a≤4M+4.

In particular every cross type and base bracket is nonzero, and the displayed private valuations prove their multiplicative independence **modulo the subgroup generated by these fixed finite cyclic constants and d₀**. Combined with the nonvanishing cyclic U-values this implies all indicated actual orbit lines are distinct.

## 4. Exact nonlinear/formal deformation of the entire finite cyclic-union table

Let \(h'=\begin{pmatrix}0&-1\\1&t+\epsilon\end{pmatrix}\) over R_N (or C[[ε]]). First prescribe
\[
\phi(-1)=-1,\qquad
\phi(U_a(t))=U_a(t+\epsilon)
\]
for the finite range of needed a≥2. These values are units and compatible by multiplicative independence of the Lucas numbers. Extend this scalar map to the subgroup also generated by d₀, by divisibility of the target unit group (constant complex units and formal logarithm/exponential on 1+εR_N). If d₀ is already related to the Lucas constants this simply determines its value; otherwise any compatible extension suffices. Set w₀' to a scalar multiple of e₁ with \(\det(w_0',h'w_0')=\phi(d_0)\), by taking a square root of this unit.

Choose \(w_1',\ldots,w_r'\in R_N^2\) with constant terms in \(\mathbb C^2\) generic so that all their indicated mixed brackets and within-orbit base brackets at ε=0 are nonzero. This is possible by avoiding finitely many lines, just as for the finite modular choices (h' at ε=0 has distinct eigenvalues and infinite projective order). These brackets are then units in R_N.

Now prescribe on the private-prime types
\[
\phi(B_{ij}(m))=\det(w_i',h'^m w_j'),\qquad
\phi(d_i)=\det(w_i',h'w_i')\quad(i\ge1).
\]
The private valuations prove compatibility with every multiplicative relation among the finite actual bracket values and the previously assigned scalar subgroup: apply the valuation at the private prime of each type, then the remaining relation lies entirely in the preceding subgroup. Extend the homomorphism to all Q× using divisibility of the target unit group, and set φ(0)=0 for brackets on the diagonal.

Every mixed bracket now matches the rank-two companion-matrix orbit exactly, including repeated shifts:
\[
\phi(\det(h^k w_i,h^\ell w_j))
=\det(h'^k w_i',h'^\ell w_j').
\]
The within-orbit case follows from the exact Chebyshev identity with its assigned U-values; the reverse order cases follow by determinant preservation and oddness. Therefore all Plücker equations hold over R_N, and simultaneous h-shifts preserve the brackets. Since U₂(t)=t, its logarithmic first-order derivative is \(1/t\ne0\), and the new trace is exactly \(t+\epsilon\) to all formal orders.

This is an actual positive finite mixed-bracket construction, not just an extraction criterion.

## 5. Exact limitation relative to the requested finite pinning witness

The g_i above are selected freely from the actual F₀ by independent finite congruence prescriptions. The deformation realizes them as **orbit representatives** \(w_i'\), not as a group action of the matrices g_i on the whole window. It preserves the actual shared h-shift action, but does not assert that for a relation involving g_i and h, a corresponding matrix representation respects that group relation.

For an arbitrary fixed finite pinning window of H, additional repeated group differences may identify cross-bracket types that were deliberately independent in the constructed window. The CRT prescription cannot be applied to arbitrary fixed representatives while preserving those extra relations. In particular we cannot take a given finite pinning tuple and freely replace each vertex by a generic g_i, because its relators are then lost. The mixed left-multiplication compatibility is still the genuinely unresolved step.

Thus cyclic repeated differences and even freely chosen finite unions of cyclic orbits can be deformed to all formal orders. What has not been obtained is a deformation of a fixed finite H pinning pattern that reaches its nilpotence bound, or a nonstandard 2D representation of H. No determinant-zero short relative word is claimed.
