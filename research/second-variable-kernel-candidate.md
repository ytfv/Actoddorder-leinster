# Second variable-kernel odd-order Leinster candidate

This is a second candidate, independent in order from the original
38,886,939-order example.

Set
\[
m=87451=7\cdot13\cdot31^2,\qquad n=69725=5^2\cdot2789.
\]
The scalar
\[
a=69631\pmod m
\]
has exact order three, and \(\gcd(a-1,m)=1\). Thus the action of
\(C_{27}\) on \(C_m\) through \(a\) has kernel \(C_9\), and the
preimage \(H\) of that kernel is cyclic of order \(9m=787059\).

The normal-subgroup classification for the core
\(K=C_m\rtimes C_{27}\) is: every normal subgroup is either contained
in \(H\), or is all of \(K\). Consequently
\[
s(K)=|K|+\sigma(|H|)
=2361177+\sigma(87451)\sigma(9)
=2361177+111216\cdot13
=3806985.
\]

The correction factor is cyclic and coprime in exponent to the core's
normal-quotient central exponent:
\[
\sigma(69725)=86490.
\]
The Goursat splitting argument therefore gives
\[
s(K\times C_{69725})=3806985\cdot86490
=2(2361177\cdot69725).
\]
Hence the proposed group has order
\[
\boxed{164633066325}
\]
and is an odd-order nonabelian Leinster candidate.

The Lean development is in Leinster/SecondCandidate*.lean. This
construction is a second example if the complete Lean build succeeds;
it does not by itself prove infinitude.


## Expanded bounded search

An optimized exact-integer C++ search is also included at
research/search_order_three_towers.cpp. It checks all eligible kernels
through \\(10^7\\), all \\(1\\le t\\le15\\), and odd correction factors
through \\(10^8\\). The completed run examined 746,921 eligible kernels,
1,190,852 active \\( (m,t) \\) pairs, and 35,635,395 candidate correction
multiples. It returned exactly the two hits already recorded above:
\\[
(1729,3,833),\\qquad (87451,3,69725).
\\]
This is evidence about that finite search box only; it is not a proof
that no further candidates exist.
