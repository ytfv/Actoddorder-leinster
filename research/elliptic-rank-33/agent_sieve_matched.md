# Matched follow-up

This research made use of the [Elliptic Curve Rank Leaderboard](https://elliptic-rank.icarm.cloud/database.json), maintained by the Institute for Computer-Aided Reasoning in Mathematics (ICARM) under NSF Grant DMS 2425401.

Run python agent_sieve_compare.py with SciPy and frozen JSON. To rebuild, run agent_sieve_match.py then agent_sieve_strata.py with Python, sympy, numpy, curl in this directory, redirecting stdout to agent_sieve_matches.json and agent_sieve_strata.json respectively. Inputs include the earlier agent_sieve_features.json and two conductor archives. Live ICARM can change. Computation here used branch dependency contents in memory.

## What is identifiable

349 trivial-torsion ICARM controls with conductor and reported lower bounds 28–32. No populated family field among them. Screen seven branch fibrations using projective modular image tests then solve c4(t)^3 c6(E)^2 = c6(t)^2 c4(E)^3 exactly and require compatible rational scaling (ratio of c6 and c4 scales a rational square). Eight matches, seven families, **zero** families with both classes. Even #4239 and #6534 both have lower bound 32. Therefore within-family supervised discrimination is unidentifiable here.

Fallback uses greedy nearest-first disjoint pairs with |Δ ln conductor| ≤ 1 (factor e), 30+ vs 28–29, separately below and above the original ID split 8000 (8000 belongs to test). No trained family parameters. Cross-family confounding may remain. This is a secondary assessment on an already explored split. Higher reported lower bound wins if its score is larger. At one slot per pair, recall equals wins / pairs. Intervals are nominal 95% exact binomial, ignoring family dependence and multiple comparisons.

## Result

The training leader W24 won 26/32, then just 2/3 on holdout, identical holdout count to the product and classical Nagao. Even 3/3 for S1to8 admits 29% recall. No validated new gate. No descent or new sampling. Of the first 40 prior #4239 candidates, 39 beat the namesake on S8 but zero beat it on W24 or N24. These are unlabeled selected equations and may have nonminimal reduction. Archive comparison is descriptive only.

For the next experiment, extract fibration polynomials from ICARM commentary on the **unmatched** controls, prioritize models recurring across both classes, then run the modular membership filter before exact root checks. Freeze families before scoring and keep entire families together for validation. Aim for at least 40 independent test pairs across distinct families (30/40 would give a nominal lower 95% limit above 0.58). Compute W8 first and evaluate W24 only as a prespecified paired comparison. Do not pay for a new descent to label this benchmark.

## Output

Columns S,W,N through 8192 then 24000, followed by S increments 1024–8192, 8192–24000, 16002–24000 and N increment 16002–24000. Good primes ≥5, upper endpoints exclusive. S sums log(#E/p), W sums −a_p log(p)/p, N sums (2−a_p)log(p)/#E. Last interval avoids archive selection primes through 16001. Point counts exact, logs floating. JSON stores cumulative triples through 1024,8192,16002,24000. Each archive line follows its control and counts strictly higher scores out of 40.

```
Pairs 32
S8 21 0.468 0.814
W8 25 0.6 0.907
N8 24 0.566 0.885
S24 21 0.468 0.814
W24 26 0.636 0.928
N24 25 0.6 0.907
S1to8 24 0.566 0.885
S8to24 21 0.468 0.814
S16to24 19 0.406 0.763
N16to24 18 0.377 0.736
Pairs 3
S8 2 0.094 0.992
W8 2 0.094 0.992
N8 2 0.094 0.992
S24 2 0.094 0.992
W24 2 0.094 0.992
N24 2 0.094 0.992
S1to8 3 0.292 1.0
S8to24 1 0.008 0.906
S16to24 0 0.0 0.708
N16to24 0 0.0 0.708
4239 17.1803 106.2302 107.8634 20.577 138.1966 140.8698 6.7872 3.3967 1.4368 14.3852
archive above 39 3 1 18 0 0 0 0 0 0
6534 18.6837 116.5771 117.3682 21.5011 142.8488 144.6569 7.0186 2.8174 0.9317 9.3636
archive above 10 0 0 1 0 0 0 1 7 7
3897 19.3876 116.8997 117.109 23.494 155.583 156.8297 6.5968 4.1064 1.6288 16.2802
3900 18.0314 112.5333 113.7225 20.9729 140.3189 142.5285 7.1213 2.9415 1.3847 13.8969
848 18.6674 115.3651 116.2878 21.5449 142.1581 144.1016 6.576 2.8774 0.8753 8.8282
8762 19.5007 113.5054 113.6523 22.8039 144.5625 145.7156 6.9118 3.3032 1.3585 13.626
archive above 0 0 0 0 0 0 0 0 0 0
8838 18.7405 112.0141 113.4503 21.4798 137.7043 140.1701 6.5741 2.7393 1.2111 12.1691
8766 19.8594 119.2385 120.3238 23.3441 151.9409 154.0383 7.7162 3.4847 1.1235 11.2991
```
