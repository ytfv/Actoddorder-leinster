# Degree-20 support-size-four finite-field sieve

**Status:** exploratory finite-field certificate only. The characteristic-zero
specialization bridge is unresolved; see [Audit 07](attack-07-specialization-audit.md).
The finite-field calculations are exact, but the claimed four-support
exclusion is not yet a theorem.

## 1. Candidate Lucas sieve

The triangular Hasse-derivative recurrence suggests the divisibility
\[
a_m=\binom{20}{m}b_m
\]
when the witness ratios are integral at a chosen prime. The identity behind
the induction is
\[
\binom{20-i}{m-i}\binom{20}{i}
=\binom{20}{m}\binom mi.
\]

The important qualification is that integrality depends on which witness
root is normalized to 1. If the normalized witness corresponds to support
index \(r\), then \(a_r=-\binom{20}{r}\). It is guaranteed to survive
reduction modulo \(p\) only if \(p\nmid\binom{20}{r}\).

The current JavaScript verifier uses a fixed-chart candidate sieve. Its
Lucas filter retains four-support sets satisfying
- \(4\in S\) or \(16\in S\);
- \(19\in S\);
- \(S\cap\{2,3,17,18\}\ne\varnothing\);
- \(10\in S\), or both \(5,15\in S\).

Exact enumeration of that filter leaves eight supports. These conditions
have not yet been justified as necessary for every possible
characteristic-zero solution; see Audit 07.

## 2. Finite-field computations

For the eight candidate supports, the verifier's two-index test modulo
17 retains four:
\[
\{3,4,10,19\},\quad
\{3,10,16,19\},\quad
\{4,10,17,19\},\quad
\{10,16,17,19\}.
\]

Modulo 13, index 10 vanishes in each retained support, leaving the triples
\[
\{3,4,19\},\quad
\{3,16,19\},\quad
\{4,17,19\},\quad
\{16,17,19\}.
\]
The JavaScript verifier excludes these in its chosen normalization chart.
An independent exact Gröbner calculation over \(\mathbb F_{13}\) also gives
the unit ideal in all three normalized-witness charts for each of these
four residual triples. The accompanying regression test checks those
twelve chart calculations and both charts of the relevant two-index
mod-17 cases.

The self-contained verifier is [sparse_four_support.js](sparse_four_support.js).
It uses exact integer and finite-field arithmetic; it is an exploratory
certificate, not by itself a characteristic-zero proof.

## 3. Consequence and boundary

The finite-field sieve narrows its fixed-chart candidate list to four
residual cases and excludes those cases in the tested charts. Because the
characteristic-zero specialization and normalization-chart bridge is
incomplete, no conclusion about all degree-20 four-support polynomials is
currently established. The exact support-size-three scan remains separate
and valid under its stated Massri hypothesis.
