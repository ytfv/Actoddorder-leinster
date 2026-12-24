# Small exact experiment for the mixed-conductor profile lattice

This experiment checks the local formula in `Leinster/CyclicP4Blocks.lean`
against explicit integer enumeration. It is diagnostic only: no numerical
pattern below is promoted to a theorem.

Take (p=3). The allowed mixed profiles satisfy
(c_2,c_3\geq0), (2\leq c_2+c_3\leq3), so there are seven:
[
(0,2),(0,3),(1,1),(1,2),(2,0),(2,1),(3,0).
]
The first primes in the progression (q\equiv1+p^3=28\pmod{81}) are
(109,271,433,757,919,1567,\ldots).

For (m) blocks with primes (q_1,\ldots,q_m), the predicted sum is
[
D_\varepsilon=(1+p)\prod_i(1+q_i)^{p+1}
+p^2\prod_i(1+q_i)^{p+1-c_{3,i}}q_i^{c_{3,i}}
+p^3\prod_i(1+q_i)^{p+1-c_{2,i}-c_{3,i}}q_i^{c_{2,i}+c_{3,i}}
+p^4\prod_iq_i^{p+1}.
]

Enumerating every profile tuple gives:

| blocks (m) | tuples | distinct sums | max-minus-min | gcd of all differences |
|---:|---:|---:|---:|---:|
| 1 | 7 | 7 | 70,897,860 | 990 |
| 2 | 49 | 49 | 540,599,554,101,467,520 | 269,280 |
| 3 | 343 | 343 | 22,527,946,162,039,695,681,160,200,960 | 116,867,520 |

The gcds factor as
- (990=2\cdot3^2\cdot5\cdot11);
- (269280=2^5\cdot3^2\cdot5\cdot11\cdot17);
- (116867520=2^6\cdot3^2\cdot5\cdot7\cdot11\cdot17\cdot31).

The factor (p^2=9) is consistent with the Lean congruence theorem:
all profile sums have the same residue modulo (p^2). The extra common
factors in these small samples are empirical and may disappear for other
parameters.

**Interpretation.** The count (7^m) of profile choices and pairwise
distinctness for these examples do not establish that the attainable sums
cover an interval or a large lattice box. The ranges grow vastly faster than
the number of sampled values. A proof of coverage must use additional
arithmetic structure in the choices of the primes (q_i), not merely count
the profiles.
