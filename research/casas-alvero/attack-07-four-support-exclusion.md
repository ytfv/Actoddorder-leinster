# Degree-20 support-size-four exclusion

**Status:** exploratory finite-field certificate only. The characteristic-zero specialization bridge is unresolved; see [Audit 07](attack-07-specialization-audit.md). The finite-field calculations are exact, but the claimed four-support exclusion is not yet a theorem.

## 1. Binomial pruning

For every prime (p), the coefficient (a_m) of (X^{20-m}) vanishes modulo (p) whenever (inom{20}{m}=0pmod p). This follows by induction from the triangular Hasse-derivative recurrence and
\[
\binom{20}{i}\binom{20-i}{m-i}
=\binom{20}{m}\binom mi.
\]
The argument needs the normalized witness index to survive reduction. This is not automatic for the fixed primes and fixed chart used below; see Audit 07.

For a support (S\\subseteq\\{2,\\ldots,19\\}) of size four, the verifier's fixed-chart Lucas sieve retains supports satisfying the following candidate filter (not yet proved necessary in characteristic zero):
- (4\in S) or (16\in S);
- (19\in S);
- (S\cap\{2,3,17,18\}\ne\varnothing);
- (10\in S), or both (5,15\in S).

Exact enumeration leaves eight supports.

## 2. The two-index residue obstruction

For a reduced support \(\{a,b\}\) in degree (d), write
\[
A=\binom da,\quad B=\binom db,\quad K=\binom ba.
\]
Normalize the first nonzero witness to 1. The normalized coefficient at (b) is (v=(A-1)/B). For actual two-index support, (v\ne0). If (y\ne0) is the other witness, put (t=y^{b-a}) and (u=y^b). The derivative and parent equations imply
\[
(K-A)t=v-A+1,\qquad u=At-A+1.
\]
For (g=\gcd(b,b-a)), it is necessary that
\[
t^{b/g}=u^{(b-a)/g}.
\]
The checker conservatively retains the degenerate case (K-A=0) only when its right-hand side also vanishes.

Applying this exact test at (p=17) leaves precisely
\[
\{3,4,10,19\},\quad
\{3,10,16,19\},\quad
\{4,10,17,19\},\quad
\{10,16,17,19\}.
\]

## 3. Reduction at 13 and final triple certificates

At (p=13), the index 10 vanishes in each of these four supports. The residual support is a nonempty subset of, respectively,
\[
\{3,4,19\},\quad
\{3,16,19\},\quad
\{4,17,19\},\quad
\{16,17,19\}.
\]
The singleton and pair routines reject the listed proper subsets in the verifier's chosen chart. Each full triple is rejected in that chart by the finite-field three-index certificate. An independent exact Gröbner calculation over \\(\\mathbb F_{13}\\) also gives the unit ideal in all three normalized-witness charts for these four residual triples. The preceding reductions at primes 2, 5, 17 and 19 still need a chart-complete specialization proof.

The self-contained verifier is [sparse_four_support.js](sparse_four_support.js). It uses integer and exact finite-field arithmetic only. It prints the eight initial supports, the four survivors after the (p=17) test, and four successful (p=13) exclusions.

## Consequence and boundary

The finite-field sieve narrows the listed four-support patterns to four residual cases and excludes those in its tested charts. Because the characteristic-zero specialization bridge is incomplete, no conclusion about all degree-20 four-support polynomials is currently established. The exact support-size-three scan remains separate and valid under its stated Massri hypothesis.
