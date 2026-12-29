# Degree 20: projective exclusion of every support-three stratum

**Status:** a complete finite-field Gröbner computation for the 816 support triples. For each fixed support, the characteristic-zero exclusion below uses the Casas–Alvero witness equations and the projective finite-field certificates; it does not require the four-recycled-root theorem. To identify support size three as the first remaining stratum, combine this with the established coefficient-support lower bound. This is a computer-assisted exclusion of the support-three stratum, not a degree-20 proof and not a formal Lean certificate of the Gröbner computations.

## 1. Centred normal form and the support-three case

Let \(f\) be a hypothetical monic Casas–Alvero polynomial of degree \(20\) over characteristic zero. Its nineteenth Hasse derivative is \(20X+c\), so its unique root is the centroid. The Casas–Alvero condition at order \(19\) says that this centroid is a root of \(f\). Translate it to zero. Then
\[
f(X)=X^{20}+\sum_{j=1}^{18}a_jX^j.
\]

The coefficient-support reduction in Marashdeh's work, together with the lower recycled-root obstruction, gives \(|S|\ge3\), where
\[
S=\{j\in\{1,\ldots,18\}:a_j\ne0\}.
\]
The first unresolved stratum is therefore \(|S|=3\). There are exactly
\[
\binom{18}{3}=816
\]
such supports.

We prove directly that none of these 816 strata contains a Casas–Alvero polynomial. The projective argument below does not use the four-recycled-root result. \(20\).

## 2. The three-witness reduction

Fix a support \(S=\{i_1,i_2,i_3\}\). For each supported derivative order \(i\in S\), choose a common root \(w_i\) of \(f\) and its \(i\)-th Hasse derivative.

For every unsupported order \(k\notin S\), choose the centroid \(w_k=0\). This is valid because
\[
D^{[k]}f(0)=a_k=0=f(0).
\]
In particular \(w_0=w_{19}=0\).

The supported witnesses are nonzero for a simpler reason that uses no recycling-set theorem. If a selected witness `w_i` were zero, then its Hasse derivative at zero would be `D^[i]f(0)=a_i≠0`, contradicting that `w_i` is a common root of `f` and `D^[i]f`. In particular, the witness vector `(w_{i_1},w_{i_2},w_{i_3})` is nonzero.

No pairwise-distinctness assumption is needed. The finite-field systems are deliberately larger than the locus of valid Casas–Alvero witnesses: they include triples with coincident coordinates and even triples with zero coordinates. The projective certificate below rules out every nonzero common zero, so it is strong enough to exclude the genuine witness vector without invoking the four-recycled-root theorem.

## 3. Eliminate the polynomial coefficients exactly

Write
\[
f(X)=\sum_{j=0}^{20}a_jX^j,\qquad a_{20}=1.
\]
The Hasse derivative equation at a supported order \(k\in S\) is
\[
D^{[k]}f(w_k)
 =\sum_{j=k}^{20}\binom jk a_jw_k^{j-k}=0.
\]
It determines \(a_k\) recursively:
\[
\boxed{\displaystyle
a_k=-\sum_{j=k+1}^{20}\binom jk a_jw_k^{j-k}.}
\]
At unsupported orders we set \(a_k=0\). Descending from \(k=19\) to \(0\), this produces every coefficient as an integer polynomial in the three witness variables. No division is used.

Finally, each selected witness is itself a root of \(f\), so the only remaining equations are
\[
F_{i_t}(w_{i_1},w_{i_2},w_{i_3})
 :=f(w_{i_t})=0,\qquad t=1,2,3.
\]
Each \(F_{i_t}\) is homogeneous of degree \(20\), because the recursively determined coefficient \(a_k\) is homogeneous of degree \(20-k\). The recurrence and these three equations are necessary for every polynomial in the support stratum.

Consequently, to exclude support \(S\), it is enough to prove that these three homogeneous equations have no nonzero common zero over \(\mathbb C\).

## 4. The finite-field projective certificate

For each support \(S\), reduce its three integer homogeneous equations modulo a prime \(p\). Compute a Gröbner basis for their ideal in
\[
\mathbb F_p[w_{i_1},w_{i_2},w_{i_3}]
\]
using graded reverse lexicographic order.

The certificate criterion is simple: if the initial ideal contains a pure power of each of the three variables,
\[
w_{i_1}^{e_1},\qquad w_{i_2}^{e_2},\qquad
w_{i_3}^{e_3},
\]
then the quotient by the initial ideal is finite-dimensional over \(\mathbb F_p\). Hence the homogeneous ideal is zero-dimensional. Its affine zero set contains the origin, and homogeneity means that any nonzero zero would generate an entire line of zeros. Therefore the origin is its **only** zero over \(\overline{\mathbb F}_p\).

This finite-field exclusion implies characteristic-zero exclusion. Suppose a nonzero complex solution of the three homogeneous equations existed. The first supported witness is nonzero by the preceding paragraph. Adjoin an auxiliary variable `s` and the equation `s w_{i_1}-1=0`. The resulting affine scheme of finite type over `Q` has a complex point, so its defining ideal is proper. By the weak Nullstellensatz it has a point over the algebraic closure of `Q`; its coordinates lie in a number field `K`. Thus we may start the valuation argument with an algebraic nonzero solution, without assuming the original complex roots were algebraic.

Choose a place of `K` above `p`. Among the nonzero witness coordinates choose one of minimum valuation and divide the whole witness vector by it. The three equations remain satisfied because they are homogeneous of degree `20`. Every normalized coordinate is integral and at least one is a unit, so reduction gives a nonzero common zero over the residue-field extension of `F_p`, hence over its algebraic closure. This contradicts the projective certificate.

This is why the computation checks **projective emptiness** (only the origin in the affine cone), rather than merely checking for solutions in \(\mathbb F_p^3\). A modular calculation that fails only after an affine normalization would not be sufficient.

## 5. Result for all 816 supports

The committed script degree20_support3_projective_sieve.py reconstructs the recurrence, computes the three residual forms for every support, and searches the fixed prime list
\[
p\in\{2,3,5,11,13\}.
\]
For each support it records a prime and the three pure-power exponents in the leading-monomial ideal, together with the Gröbner-basis size.

The complete run found a certificate for **all 816 of 816 support triples**:

| Prime | Number of support triples certified |
|---:|---:|
| \(2\) | 560 |
| \(3\) | 167 |
| \(5\) | 58 |
| \(11\) | 25 |
| \(13\) | 6 |
| **Total** | **816** |

For 724 supports all three pure powers already have degree \(20\). The largest recorded pure-power exponent is \(58\), and the largest Gröbner-basis size is \(77\). The CSV table is generated by the script at
research/casas-alvero/degree20_support3_projective_certificates.csv.

The script pins SymPy 1.14.0 and asserts the full support count and prime distribution. It uses exact arithmetic over prime fields; no floating-point computation enters the certificate search.

## 6. Mathematical conclusion and remaining work

The finite-field Gröbner calculation excludes every degree-20 polynomial whose centred coefficient support has exactly three elements; this fixed-support exclusion does not use a recycled-root theorem. Combined with the support lower bound \(|S|\ge3\), this removes the entire first unresolved support stratum.

It does **not** settle degree \(20\): supports of size at least four remain. Nor does it solve the unrestricted Casas–Alvero conjecture.

The calculation is reproducible but is not yet a formal Lean proof of the 816 Gröbner computations. The next formalisation step is to export independently checkable Buchberger / ideal-membership certificates and verify them with a small checker. The isolated GitHub Actions workflow reruns the exact SymPy computation and uploads the resulting CSV as an artifact; it does not substitute for that future proof-checker formalisation.

## References

- M. F. Marashdeh, [*A descent-set obstruction for the Casas-Alvero conjecture*](https://arxiv.org/abs/2608.14726), for the support reduction and recycled-root lower bound.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/2612.04894v1), for independent degree-20 multiplicity and p-adic constraints used elsewhere in this repository.
