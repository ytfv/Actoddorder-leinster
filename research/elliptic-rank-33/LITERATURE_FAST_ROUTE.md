# Fast literature-based rank-33 search (2026-12-29)

The quickest credible method is a pipeline, not a guaranteed construction of rank 33. The record is rank at least 32. Neither a high Euler-product score nor a large Selmer dimension proves a lower bound.

## 1. Raise the generic starting rank
Noam Elkies, [arXiv:2608.25406v1](https://arxiv.org/abs/2608.25406), Theorem 3 gives explicit rank-at-least-18 rational base changes and rank-at-least-19 paired covers of a rank-17 K3 fibration. The parent has the historical rank-28 fiber.

For the first cover, `u^2=4225*t^2+38636*t+289444`, substitute `u=65*t+r`. This gives `t=(289444-r^2)/(130*r-38636)`. The second cover is `v^2=54756*t^2-3269604*t+22473889`. Their simultaneous cover is genus one with positive rank, so sample its rational points and other promising pairs. The 39,120 bisection cosets in the paper are possible base changes, not a guarantee of unequal or high-rank specializations.

Executed: rank18_basechange.js, a first sample of 194,711 rational conic parameters, |m|,n<=400 with r=500*m/n. Exact cover substitution checked on the 50 retained candidate equations. All 50 also have 17 independent inherited sections, certified using rational square roots, exact finite-field Kummer-character rows and trivial torsion. See rank18_section_certificates.json. The extra section of the cover is not yet explicitly specialized; individual rank 18 remains unproved in these files.

A separate exact square-condition check of the same 194,711 parameters identified t=-190/13 with r=158, u=65*t+158, v=117689/13, lying on both published covers. This verifies a parameter, not rank 19. Use the explicit base change maps or reconstruct the missing sections before claiming an improvement.

Known downside: the rational cover map increases parameter height and coefficient size; higher generic rank is a plausible advantage, not a measured speedup in finding rank 33.

## 2. Scale the sieve and calibrate
Elkies–Klagsbrun [ANTS XIV 2020, §§2–3, 6](https://www.math.auckland.ac.nz/~sgal018/ANTS/papers/Elkies-Klagsbrun.pdf): precompute point counts by projective residue, sum log(N_p/p) as scaled integers over periodic residue arrays, then rerank survivors at successively larger prime bounds. Their implementation uses cache-local periodic vector additions with initial bounds around 2^13 to 2^16, refinements to 2^18. The initial cutoff retains approximately one in a thousand; calibrate this on record controls instead of arbitrarily cutting candidates. The present quick JS run uses modest bounds 251 and 1009; scores are intentionally preliminary. Optimize C/SIMD before widening parameter boxes. Use published #4239 and other rank-31/32 controls in the correct family.

## 3. Spend expensive computations only on survivors
Elkies–Klagsbrun §5: compute descent-based upper bounds, reject those below target, then search rational points on suitable coverings. For trivial torsion consider the cubic 2-division field, Brumer–Kramer and Selmer parity. [Jain rankbound](https://github.com/rjain2470/rankbound) is a relevant implementation; its claimed certificates and hypotheses need verification on each use. For point discovery, reduced 2-coverings, 4-descent or lattice-based point finding are preferable to scanning enormous integer x ranges. PARI ellrank and Magma are possible engines subject to availability. Use the 17-19 inherited section classes as seeds and only count independent new classes modulo known ones; a Selmer upper bound is not a point.

## 4. Certify exactly
Provide an integral nonsingular model and 33 points, independently check the Kummer or rigorous height certificate. Existing certify_points.py already reproduces independent rank 32 for #4239. Run this on all genuinely new points. Separate rank >=33 and equality of rank 33.

## Priority
Run the X1152 record-producing family at scale in parallel with rank-18/19 cover trials. Investigate the more recent X2820 and X1932 fibrations for smaller coefficient and conductor models. Most important next bottleneck: specialized explicit section recovery and 2-descent filters, not more low-cutoff heuristic screening. No rank-33 result is claimed.
