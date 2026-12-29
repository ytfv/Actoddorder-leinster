# ICARM score validation

This research made use of the [Elliptic Curve Rank Leaderboard](https://elliptic-rank.icarm.cloud/database.json), maintained by the Institute for Computer-Aided Reasoning in Mathematics (ICARM) under NSF Grant DMS 2425401.

Run `node agent_sieve_benchmark.js` with the frozen feature file. To refresh from exact models run `python agent_sieve_features.py > agent_sieve_features.json` (NumPy, SymPy, curl, sibling conductor archives). The live database may revise entries. In the initial run archive records were passed in memory from the same branch files. No descents. Rows are ID, reported rank lower bound, natural log of conductor, ICARM naive height, then cumulative triples S,W,good-count at each cutoff. Archive rows use family@t and null labels and sizes.

The 9207-entry download yielded 1212 trivial-torsion records with conductor and reported lower bound 20–32. The split fixed before computing scores trains on IDs below 8000 and evaluates on larger IDs, with no claim of family independence. The label is reported lower bound ≥30, not true rank. The two evaluation sets share positives. We do not interpret the archive as negatives. Its first 40 entries each from 4239 and 8762 were selected previously and may use nonminimal models.

For good primes 5 ≤ p < cutoff, S sums log(#E(Fp)/p), W sums −a_p log(p)/p. N and H rank by increasing size with largest first. SN and SH use standardized logistic regression with size and S. Bands uses four disjoint S increments. Full adds N,H,W8192 and good count. Omit subtracts S below the named cutoff from S8192 to simulate leaving out selection primes. Actual historical selection primes are unknown.

## Interpretation

At a 10% budget on 355 held-out curves, S8192 recovers 0/95, omit1024 6/95, bands 28/95 (29.5%), and N alone 36/95 (37.9%, the maximum possible here). On the 130 harder controls, the same figures are 2, 4, 11 and 13 out of 95. The near-perfect conductor separation makes this a poor proxy for new searches within one family. Do not optimize for large conductor on that evidence.

Secondary diagnostic compares 30+ against 28–29 pairs within 10 natural log units of conductor. Omit1024 wins 74.7% in training and 71.9% on holdout, but the latter reuses just 16 positives and 15 negatives and size alone does better. W8192 drops from 76.9% to 54.7%. No robust incremental gain established. The archive shift is substantial too. A new shortlist based on these features is unwarranted. Future tests need more controls matched by family, size and selection method.

## Reproduction output

Each group lists AUC then counts recovered at ceiling 5%, 10%, 25% budgets. Divide counts by 95 for recall. Matched results are fractions of winning pairs with half credit for ties.

```
n 355 positive 95
N 0.999 18 36 89
H 0.996 18 36 86
S256 0.123 0 0 5
W256 0.109 0 1 3
SN256 1.000 18 36 89
SH256 0.996 18 36 87
S1024 0.083 0 0 2
W1024 0.088 0 0 0
SN1024 1.000 18 36 89
SH1024 0.996 18 36 87
S4096 0.074 0 0 0
W4096 0.155 0 0 0
SN4096 0.999 18 36 88
SH4096 0.994 18 36 87
S8192 0.087 0 0 0
W8192 0.215 0 0 3
SN8192 0.998 18 36 87
SH8192 0.993 18 36 86
omit256 0.410 0 3 13
omit1024 0.518 2 6 22
omit4096 0.543 6 10 25
bands 0.832 15 28 54
full 0.994 18 36 86
n 130 positive 95
N 0.995 7 13 33
H 0.969 7 13 33
S256 0.241 5 8 15
W256 0.247 5 7 15
SN256 0.998 7 13 33
SH256 0.974 7 13 33
S1024 0.189 4 6 14
W1024 0.169 2 5 13
SN1024 0.996 7 13 33
SH1024 0.968 7 13 33
S4096 0.151 0 2 11
W4096 0.174 0 0 13
SN4096 0.995 7 13 33
SH4096 0.959 7 13 33
S8192 0.133 0 2 11
W8192 0.128 0 2 11
SN8192 0.985 7 13 33
SH8192 0.952 7 13 33
omit256 0.230 0 4 17
omit1024 0.296 1 4 19
omit4096 0.325 4 7 18
bands 0.639 6 11 31
full 0.957 7 13 33
S8192 archive above held-out positive median 28
W8192 archive above held-out positive median 0
omit1024 archive above held-out positive median 0
bands archive above held-out positive median 0
matched pairs, distinct positives, distinct negatives 1073 70 113
N 0.609
H 0.646
S256 0.480
S1024 0.552
S4096 0.621
S8192 0.701
W8192 0.769
omit1024 0.747
omit4096 0.740
matched pairs, distinct positives, distinct negatives 64 16 15
N 0.813
H 0.875
S256 0.109
S1024 0.094
S4096 0.203
S8192 0.234
W8192 0.547
omit1024 0.719
omit4096 0.578
```
