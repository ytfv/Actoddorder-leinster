# Bounded search for cyclic corrections to the (C_7\times C_{13}\times C_{q^e}) core

This records an exact, bounded computation. It is not an infinitude
argument and does not establish that the listed candidates are the only
ones.

## Core family and exact target

Let (q\equiv1\pmod3) be prime and (e\ge1). Take
\[
B(q,e)=(C_7\times C_{13}\times C_{q^e})\rtimes C_{27},
\]
where the action factors through (C_3) and is fixed-point-free on each
cyclic kernel factor. The action kernel has order 9, so its preimage is
cyclic of order (9\cdot7\cdot13\cdot q^e). Under the corresponding
normal-subgroup classification,
\[
|B(q,e)|=2457q^e,
\qquad
D(B(q,e))=1456\,\sigma(q^e)+2457q^e.
\]
A cyclic correction (C_n) is arithmetically suitable precisely when
\[
\frac{\sigma(n)}n=
R(q,e):=
\frac{4914q^e}{1456\sigma(q^e)+2457q^e},
\]
and (3\nmid n) so that the quotient-centre/Goursat splitting criterion
for the core applies.

Write the reduced target as (A/B). Necessarily (B\mid n), so the
search parametrises (n=Bk), with (k) odd and (3\nmid Bk), and tests
the exact integer identity
\[
B\,\sigma(Bk)=A\,Bk.
\]
All comparisons are exact; no floating-point abundancy tests are used.

## Search results

Two bounded searches were run using integer factorisation and the
multiplicative formula for (sigma).

1. For all primes (q\le100000) with (q\equiv1\pmod3), exponents
   (e\in\{1,2\}), and odd multipliers (k\le2000), the only hits were:
   - (q=19,e=1): (R=1026/833), (k=1), (n=833=7^2\cdot17).
   - (q=31,e=2): (R=17298/13945), (k=5),
     (n=69725=5^2\cdot2789).

2. For all primes (q\le5000) with (q\equiv1\pmod3), exponents
   (1\le e\le4), and odd multipliers (k\le1000), the same two hits
   were found and no additional ones.

The second hit is the correction (C_{25}\times C_{2789}), since
\[
\frac{\sigma(25)\sigma(2789)}{25\cdot2789}
=\frac{31\cdot2790}{69725}
=\frac{17298}{13945}.
\]

## Interpretation and next arithmetic target

The search recovers the two known parameter choices in this restricted
family. It does not prove that no other (q,e,n) work: the bounds on
(q,e,k) are finite, and the factorisation of (B) becomes harder as
(q^e) grows.

A useful next step is to exploit the reduced denominator (B) and
2-adic valuation of (A) before factoring (Bk). For every target here,
(v_2(A)=1), so an odd correction (n) must have exactly one prime-power
factor (p^f) whose divisor sum is even with 2-adic valuation one; all
other prime-power divisor sums must be odd. This sharply constrains the
exponent pattern of (n), but no general exclusion or construction has
yet been proved.
