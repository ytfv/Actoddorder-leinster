# Independent descent priorities

No strong record-level lead. If two jobs are available, try the first two below. Both have root number -1, so odd analytic rank is possible. The first has the strongest extended trace score of the five. The second retains an estimate above 33 but has weaker late traces. Check for newer concurrent work before dispatch. Cost is uncertain near 10^149, even with complete support.

|family and t|log10 conductor|root|trace score to 1M|optimized at 300k|optimized at 1M|
|---|---:|---:|---:|---:|---:|
|8838 1265/2054|148.979|-1|7.513|35.716|34.096|
|3897 -14137/9312|147.638|-1|6.265|35.520|33.824|
|3897 24517/9508|144.297|+1|7.118|35.120|33.527|
|8838 -1165/1099|140.166|+1|6.890|34.048|32.571|
|8838 3895/279|140.494|-1|6.770|33.754|32.185|
|4239 -2868768/362209 control|≤179.836|uncomputed|10.497|42.241|40.520|

For +1 a central order above 32 requires at least 34. All explicit-formula values are floating-point estimates of GRH analytic majorants. No algebraic exclusions follow. No descent was run.

## Reproduction

Run python agent_candidate_local.py with cypari2 2.2.4, NumPy and SymPy from this directory. Compare parsed JSON lines with agent_candidate_local.jsonl. The saved runs used the same input records in memory and separate passes. The first 63 records cover the 70 probable-complete archive entries minus the seven coordinator models from 52620780284. For each raw factor PARI isprime and division through residual one verify support. elllocalred gives exact conductor exponents and ellrootno gives the finite signs. The support column retains only positive conductor exponents, not every prime dividing a nonminimal equation. For the exact rank-32 control model only, the large residual was not fully factored. Use it as a conductor multiple after checking it has no prime through one million. Its trace scores use exact local counts through that cutoff.

The late entries sum -a_p/p over good primes in consecutive intervals starting above 12007 and ending at 100000, 300000 and optionally 1000000. The largest two-interval sum among 63 was 6.095 versus 8.494 on the record. For the longer run take the five largest sums with log10 N ≤150 and optimized estimate ≥33 at 300000. These are prioritization choices only.

## Test function

Follow agent_candidate_explicit.md with the triangle replaced by the autocorrelation of an eight-bin real step function of width h per bin, h=log(B)/8. Its Fourier transform is a squared modulus. For bin amplitudes v, interpolate R_j=sum_i v_i v_(i+j) linearly, R_8=0. Replace the constant coefficient by R_0, the prime weights by R(log q) and the gamma integrand numerator by R_0-R(u). The denominator becomes h(sum v)^2. Integrating each slope against -log(1-exp(-u)) gives the dilogarithm differences in fit. Minimize the numerator v' M v at fixed sum via M inverse times ones after checking positive definiteness. One bin recovers the triangle. Estimates below 33 rose from 16 at 100k to 22 at 300k with one bin and 23 with eight bins. Increasing the cutoff had the larger effect.
